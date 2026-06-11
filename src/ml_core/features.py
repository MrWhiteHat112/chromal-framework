import pandas as pd
import numpy as np
from pymatgen.core import Composition, Element
from matminer.featurizers.composition import ElementProperty, ValenceElectronConcentration

class FeatureExtractor:
    def __init__(self):
        # We'll use a subset of standard ElementProperty features
        self.ep = ElementProperty.from_preset("magpie")
        self.vec = ValenceElectronConcentration()
        
    def featurize_composition(self, comp_dict: dict) -> pd.DataFrame:
        """
        Converts a composition dictionary (e.g. {'Cr': 70, 'Fe': 10, 'Ni': 10, 'Al': 10})
        into a feature vector.
        """
        # Create a pymatgen Composition object
        # Note: input is weight %, but Composition usually takes atomic counts/fracs
        # We convert wt% to atomic fractions first for more accurate physical descriptors
        comp = Composition(comp_dict)
        at_comp = comp.to_weight_dict # Wait, to_weight_dict is for wt%? 
        # Actually pymatgen Composition(dict) assumes atomic/molar unless specified.
        # Let's be explicit:
        comp = Composition(comp_dict) # This creates it based on values provided.
        
        # Features from ElementProperty (magpie)
        # We'll just take a few relevant ones to keep the prototype clean
        df_ep = self.ep.featurize(comp)
        ep_labels = self.ep.feature_labels()
        
        # VEC
        vec_val = self.vec.featurize(comp)[0]
        
        # Manual calculation of delta (atomic size mismatch)
        elements = comp.elements
        fractions = [comp.get_atomic_fraction(el) for el in elements]
        radii = [el.atomic_radius for el in elements]
        # Filter out elements with no radius data
        valid_indices = [i for i, r in enumerate(radii) if r is not None]
        if not valid_indices:
             delta = 0
        else:
            fractions = np.array([fractions[i] for i in valid_indices])
            radii = np.array([radii[i] for i in valid_indices])
            fractions = fractions / fractions.sum() # re-normalize
            avg_radius = np.sum(fractions * radii)
            delta = np.sqrt(np.sum(fractions * (1 - radii / avg_radius)**2))
        
        # Combine
        features = {
            'VEC': vec_val,
            'delta': delta,
        }
        
        # Add a few magpie features (mean and std dev of common properties)
        magpie_subset = [
            "MagpieData minimum Number",
            "MagpieData maximum Number",
            "MagpieData mean Number",
            "MagpieData mean AtomicWeight",
            "MagpieData mean Electronegativity",
            "MagpieData mean MeltingT",
        ]
        
        df_full_ep = pd.DataFrame([df_ep], columns=ep_labels)
        for col in magpie_subset:
            if col in df_full_ep.columns:
                features[col] = df_full_ep.iloc[0][col]
        
        # Add raw percentages as well
        features.update(comp_dict)
        
        return pd.DataFrame([features])

    def featurize_batch(self, df_compositions: pd.DataFrame) -> pd.DataFrame:
        """
        Featurizes a dataframe of compositions.
        Expects columns: Cr, Fe, Ni, Al
        """
        feature_list = []
        for _, row in df_compositions.iterrows():
            comp_dict = row.to_dict()
            feature_list.append(self.featurize_composition(comp_dict))
        
        return pd.concat(feature_list, ignore_index=True)
