import torch
from botorch.models import SingleTaskGP
from botorch.fit import fit_gpytorch_mll
from botorch.acquisition import ExpectedImprovement
from botorch.optim import optimize_acqf
from gpytorch.mlls import ExactMarginalLogLikelihood
import numpy as np
import pandas as pd
from .features import FeatureExtractor

class AlloyOptimizer:
    def __init__(self, feature_extractor: FeatureExtractor):
        self.fe = feature_extractor
        # Composition bounds: Cr, Fe, Ni, Al
        # Note: These are wt% ranges from the plan
        self.bounds = torch.tensor([
            [50.0, 5.0, 5.0, 2.0],  # Lower bounds
            [80.0, 25.0, 25.0, 12.0] # Upper bounds
        ])
        
    def _train_gp(self, train_x, train_y):
        """
        Trains a BoTorch SingleTaskGP on composition vectors.
        train_x: tensor of shape (n, 4) - compositions
        train_y: tensor of shape (n, 1) - target property (e.g. -DBTT for maximization)
        """
        model = SingleTaskGP(train_x, train_y)
        mll = ExactMarginalLogLikelihood(model.likelihood, model)
        fit_gpytorch_mll(mll)
        return model

    def suggest_compositions(self, train_df: pd.DataFrame, target_col: str, n_suggestions: int = 3):
        """
        Suggests the next best compositions to minimize the target.
        train_df: DataFrame with columns Cr, Fe, Ni, Al, and the target column
        """
        # BoTorch maximizes by default, so we use -target for minimization
        train_x = torch.tensor(train_df[['Cr', 'Fe', 'Ni', 'Al']].values, dtype=torch.double)
        train_y = torch.tensor(-train_df[[target_col]].values, dtype=torch.double)
        
        # Standardize targets
        train_y = (train_y - train_y.mean()) / train_y.std()
        
        gp = self._train_gp(train_x, train_y)
        
        # Acquisition function: Expected Improvement
        best_f = train_y.max().item()
        ei = ExpectedImprovement(model=gp, best_f=best_f)
        
        # Equality constraint: sum of elements = 100
        # sum(x) = 100 -> A * x = b
        constraints = [
            (torch.tensor([0, 1, 2, 3]), torch.tensor([1.0, 1.0, 1.0, 1.0]), 100.0)
        ]
        
        # Optimize acquisition function
        # We'll use sequential optimization for multiple suggestions
        new_candidates, _ = optimize_acqf(
            acq_function=ei,
            bounds=self.bounds,
            q=n_suggestions,
            num_restarts=10,
            raw_samples=100,
            equality_constraints=constraints
        )
        
        # Convert back to DataFrame
        suggestions_df = pd.DataFrame(
            new_candidates.detach().numpy(),
            columns=['Cr', 'Fe', 'Ni', 'Al']
        )
        
        return suggestions_df
