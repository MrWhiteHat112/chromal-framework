# Open-Source Thermodynamic Databases for High-Entropy Alloys (HEAs)

This document provides a list of open-source thermodynamic databases (TDB files) compatible with **pyCalphad**, with a particular focus on **Chromium (Cr)-based** systems and common HEA constituents (Fe, Ni, Al, Co, Mn, etc.).

---

## 1. Primary HEA Databases

### **HEAv2.tdb (Hallstedt et al.)**
*   **Elements:** Al, C, Co, Cr, Fe, Mn, Ni
*   **Description:** Specifically assessed for High-Entropy Alloys. This is widely considered the "gold standard" for open-source HEA research in the Cantor alloy system and its Al/C variations.
*   **Source:** Materials Genome Foundation
*   **Download:** [HEAv2.tdb (Raw GitHub)](https://raw.githubusercontent.com/Materials-Genome-Foundation/TDB-files/master/HEA/HEA_v2.tdb)

### **NIST AlCoCrNi (Liu et al. 2016)**
*   **Elements:** Al, Co, Cr, Ni
*   **Description:** Developed by Richard Otis and Zi-Kui Liu (the creators of pyCalphad). It is highly optimized for the Al-Co-Cr-Ni system and is frequently used in pyCalphad tutorials.
*   **Source:** NIST Materials Data Repository
*   **Download:** [AlCoCrNi-2016Liu.TDB](https://get.nist.gov/mdr/handle/11256/739) (Search for the .tdb file in the landing page)

### **MatCalc Open Databases (mc_fe.tdb & mc_ni.tdb)**
*   **Elements:** Fe, Al, B, C, Co, Cr, Cu, Mn, Mo, N, Nb, Ni, Si, Ta, Ti, V, W, etc.
*   **Description:** MatCalc Engineering provides "Basic" versions of their industrial databases under the Open Database License (ODbL).
    *   **mc_fe.tdb:** Optimized for steels, including **9–12% Cr steels** and high-Cr ferritic superalloys.
    *   **mc_ni.tdb:** Optimized for Ni-base superalloys, covering Cr-rich phases like **Sigma ($\sigma$)** and **Laves**.
*   **Download:** [MatCalc Official Open Databases](https://www.matcalc.at/index.php/databases/open-databases)
    *   [mc_fe_v2.062.tdb (Fe-rich)](https://www.matcalc.at/images/stories/Download/Database/mc_fe_v2.062.tdb)
    *   [mc_ni_v2.011.tdb (Ni-rich)](https://www.matcalc.at/images/stories/Download/Database/mc_ni_v2.011.tdb)

---

## 2. Chromium-Rich & Refractory Databases

### **NIMS CRFENI.tdb**
*   **Elements:** Cr, Fe, Ni
*   **Description:** A high-quality assessment of the fundamental Cr-Fe-Ni ternary system. This is the "backbone" for almost all Cr-rich stainless steels and superalloys.
*   **Source:** National Institute for Materials Science (NIMS)
*   **Download:** [NIMS MatNavi CPDDB](https://cpddb.nims.go.jp/en/) (Requires free registration).
*   **Alternative Mirror:** [CRFENI.TDB (GitHub Mirror)](https://github.com/richardotis/pycalphad-sandbox/blob/master/CRFENI.TDB)

### **GHEA (Genoa High Entropy Alloys)**
*   **Elements:** Al, Co, Cr, Fe, Ni, Mo, Ta, W, C
*   **Description:** Specifically cited for **Cr-based BCC-A2** solid solutions and refractory HEAs. Includes critical intermetallic phases like $\sigma$, Laves-C14, and $\mu$.
*   **Access:** Usually requires contacting the [COMAT Group (University of Genoa)](https://www.comat.unige.it/projects/ghea-database) or searching supplementary material for *Gambaro et al. (2024)*.

### **Refractory Binary Assessments (Cr-X)**
For ultra-high temperature Cr-based alloys, you can combine these specific binary assessments found in the **TDBDB** or **SGTE** collections:
*   **Cr-Nb:** [Jiang et al. (2018)](https://doi.org/10.1016/j.calphad.2018.06.002) - High-quality 3rd gen assessment.
*   **Cr-Ta:** [Jiang et al. (2019)](https://doi.org/10.1515/ijmr-2019-1101) - Includes Laves C14/C15 polytypes.
*   **Cr-Mo:** [Frisk (1991)](https://doi.org/10.1016/0364-5916(91)90030-S) - Standard assessment for the continuous BCC solid solution.
*   **Download Source:** Search for these authors on [TDBDB](https://avdwgroup.engin.brown.edu/).

---

## 3. General & Specialized Databases

### **COST507 (Light Metal Alloys)**
*   **Elements:** 27 components (including **Cr, Mo, Nb, Ta, Ti, Zr**, Al, Fe, Ni, etc.)
*   **Description:** A classic database developed for light alloys but contains the most comprehensive **open-source refractory metal parameters** available in a single file.
*   **Download:** [COST507.tdb (Fixed for pyCalphad)](https://gist.github.com/bocklund/c4714ddbc0500c78e6fe255a763e7550)

### **Refractory HEA Resources (ULTERA Project)**
*   **Elements:** Cr, Mo, Nb, Ta, V, W
*   **Description:** The ULTERA project (Texas A&M) uses **ESPEI** to generate databases for refractory HEAs.
*   **Access:** [ULTERA Data Portal](https://ultera.org) or [PhaseForge GitHub](https://github.com/PhasesResearchLab/PhaseForge).

---

## 4. Commercial / Premium Databases

> These require a paid license but offer the most comprehensive, validated assessments for production-grade HEA modeling.

### **TCHEA8 (Thermo-Calc Software)**
*   **Elements (27):** Al, B, C, Co, Cr, Cu, Fe, Hf, Ir, Mn, Mo, N, Nb, Ni, O, Re, Rh, Ru, Si, Sn, Ta, Ti, V, W, Y, Zn, Zr
*   **Phases:** 713 assessed phases (FCC, BCC, HCP, B2, σ, Laves, µ, liquid, etc.)
*   **Description:** The industry-standard database for HEA/MPEA/CCA thermodynamic modeling. v8 (2025b) added **Oxygen** for oxidation modeling. Includes thermophysical properties (density, viscosity, thermal conductivity) and elastic constants. Compatible with the **MOBHEA** mobility database for kinetic simulations (Scheil solidification, diffusion).
*   **Software:** [Thermo-Calc](https://thermocalc.com/) (commercial license required)
*   **Info:** [TCHEA Database Page](https://thermocalc.com/products/databases/high-entropy-alloys/)

### **PanHEA (CompuTherm / Pandat)**
*   **Elements (21+):** Al, Co, Cr, Cu, Fe, Hf, Mn, Mo, Nb, Ni, Si, Sn, Ta, Ti, V, W, Zr, and more
*   **Description:** A three-part database suite for the Pandat™ software:
    *   **PanHEA_TH** — Thermodynamic (phase equilibria, solidification)
    *   **PanHEA_MB** — Atomic mobility (diffusion, kinetics)
    *   **PanHEA_TP** — Thermophysical properties (molar volume, surface tension, viscosity)
*   **Strengths:** Excellent for **high-throughput screening** and **eutectic HEA design**. Supports solidification simulations (Scheil, PanSolidification modules).
*   **Software:** [Pandat™](https://computherm.com/pandat) (commercial license required)
*   **Info:** [PanHEA Page](https://computherm.com/panhea)

### **PanRHEA (CompuTherm / Pandat)**
*   **Elements:** Cr, Hf, Mo, Nb, Re, Ta, Ti, V, W, Zr (refractory-focused)
*   **Description:** A dedicated database for **Refractory High-Entropy Alloys (RHEAs)**, following the same TH/MB/TP structure as PanHEA. Optimized for the distinct phase behaviors (BCC solid solutions, Laves, σ) of refractory systems at ultra-high temperatures.
*   **Software:** [Pandat™](https://computherm.com/pandat) (commercial license required)
*   **Info:** [PanRHEA Page](https://computherm.com/panrhea)

### **MatCalc Engineering Premium (mc_hea.tdb)**
*   **Elements:** Broad coverage including Al, Co, Cr, Cu, Fe, Mn, Mo, Nb, Ni, Si, Ta, Ti, V, W
*   **Description:** MatCalc Engineering offers premium databases (`mc_hea`) beyond the open "Basic" versions listed in Section 1. These include refined HEA-specific interaction parameters and are validated against a wider range of experimental data. Includes precipitation kinetics modeling.
*   **Software:** [MatCalc](https://matcalc-engineering.com/) (license required for premium)
*   **Info:** [MatCalc Databases](https://matcalc-engineering.com/databases/)

---

## 5. Additional Open-Source & Community Databases

### **OpenCalphad Community Databases**
*   **Elements:** Varies by system (solder, light alloy, and contributed multicomponent files)
*   **Description:** OpenCalphad is a free, open-source CALPHAD software that supports standard TDB files. While it doesn't ship a single dedicated HEA database, the community maintains various contributed TDB files. TDB files from Thermo-Calc, Pandat, or literature sources are generally compatible.
*   **Download:** [OpenCalphad Databases](http://www.opencalphad.org/)
*   **GitHub:** [OpenCalphad GitHub](https://github.com/sundmanbo/opencalphad)

### **SGTE Unary (PURE5) Database**
*   **Elements:** All elements from H to Pu
*   **Description:** The foundation of nearly all CALPHAD databases. Contains assessed Gibbs energy functions for pure elements in all their stable and metastable modifications (298.15 K to gaseous state). **Essential reference** — any custom-assembled HEA database *must* use consistent unary descriptions.
*   **Access:** [SGTE Website](https://www.sgte.net/) (the standard SGTE Unary 5.0 data is embedded in most commercial software; standalone versions require SGTE membership)
*   **Note:** The open **COST507.tdb** (Section 3) uses SGTE-compatible unary data.

### **Ti-Hf-Zr-Nb-Ta Quinary Assessment**
*   **Elements:** Ti, Hf, Zr, Nb, Ta
*   **Description:** A comprehensive CALPHAD assessment for the prototypical refractory HEA system (Senkov alloy family). Includes BCC and HCP phase modeling critical for predicting the BCC→HCP decomposition at intermediate temperatures (500–1000 °C). Published TDB files are available in supplementary materials of recent papers.
*   **Key References:** Search for *"CALPHAD assessment Ti-Hf-Zr-Nb-Ta"* in journals: *CALPHAD*, *Acta Materialia*, *Journal of Alloys and Compounds*.
*   **Tip:** Check supplementary materials — authors increasingly share .tdb files on Zenodo or GitHub.

### **ESPEI-Generated Custom Databases**
*   **Elements:** User-defined (any system supported by pycalphad)
*   **Description:** ESPEI (Extensible Self-optimizing Phase Equilibria Infrastructure) lets you build your own CALPHAD databases from scratch using Bayesian parameter estimation. Ideal for **niche HEA systems** not covered by existing databases.
*   **Software:** [ESPEI Docs](https://espei.org) | [GitHub](https://github.com/PhasesResearchLab/ESPEI)
*   **Workflow:** Input experimental data (phase boundaries, enthalpies, activities) → ESPEI fits Gibbs energy parameters → outputs a validated .tdb file.

---

## 6. Data-Driven & ML-Oriented HEA Resources

> Not CALPHAD TDB databases per se, but highly valuable for screening, validation, and ML-integrated workflows.

### **COD'HEM (Consolidated Database of High Entropy Materials)**
*   **Data Type:** Experimentally measured mechanical properties (yield strength, UTS, Young's modulus, hardness)
*   **Description:** A curated, open-access database maintained by the MCDC group at Clemson University. Query by composition, phases, and properties. Ideal for validating CALPHAD-predicted phase assemblages against experimental outcomes.
*   **Access:** [COD'HEM (Clemson)](https://codhem.clemson.edu/)

### **ULTERA + Zenodo Datasets**
*   **Data Type:** Composition–property–phase data for refractory HEAs/CCAs
*   **Description:** The ULTERA (ULtrahigh TEmperature Refractory Alloys) project at Texas A&M curates mechanical, thermodynamic, and phase data specifically for refractory MPEAs. Datasets are published on Zenodo with DOI-backed citations.
*   **Access:** [ULTERA Portal](https://ultera.org) | [Zenodo Datasets](https://zenodo.org/communities/ultera)

### **Kaggle & Mendeley HEA Datasets**
*   **Data Type:** Composition–phase–property tabular data (CSV/Excel)
*   **Description:** Community-curated datasets aggregating HEA literature data. Useful for ML model training (phase prediction, hardness regression). Not CALPHAD-compatible directly, but excellent for cross-validation.
*   **Search:** [Kaggle "high entropy alloy"](https://www.kaggle.com/search?q=high+entropy+alloy) | [Mendeley Data](https://data.mendeley.com/)

---

## 7. Meta-Search Engines (Finding New Databases)

If you need a specific system (e.g., **Cr-Ta-Si** or **Cr-Nb**), use these search engines to find TDB files published in academic literature:

*   **TDBDB (Thermodynamic DataBase DataBase):** [avdwgroup.engin.brown.edu](https://avdwgroup.engin.brown.edu/)
    *   Maintained by the Axel van de Walle group. Search by elements to find the exact .tdb file from a paper.
*   **NIMS Materials Database:** [mits.nims.go.jp](https://mits.nims.go.jp/)
*   **Journal Supplementary Materials:** When you find a relevant paper in *CALPHAD*, *Acta Materialia*, or *Journal of Alloys and Compounds*, always check the **Supplementary Material** / **Data Availability** section for .tdb files.
*   **GitHub Search:** Search for `extension:tdb CALPHAD` or `HEA tdb` on [GitHub](https://github.com/search) to find researcher-shared databases.
*   **Zenodo:** Search for `"thermodynamic database" "high entropy"` on [Zenodo](https://zenodo.org/) for DOI-backed, citable datasets.

---

## 8. Integration with pyCalphad

To use these databases in your Python environment:

```python
from pycalphad import Database, equilibrium, variables as v

# 1. Load the database (ensure the file is in your directory)
dbf = Database('HEAv2.tdb')

# 2. Define your components (Always include 'VA' for vacancies)
components = ['CR', 'FE', 'NI', 'AL', 'VA']

# 3. Select phases (Check the TDB file for exact names, e.g., BCC_A2, FCC_A1)
# Tip: Open the .tdb in a text editor to see phase names
phases = ['LIQUID', 'BCC_A2', 'FCC_A1', 'B2_REWARD']

# 4. Define conditions
# Example: Cr-based alloy with 10% Fe, 10% Ni, 5% Al at 1200K
conditions = {
    v.X('FE'): 0.1,
    v.X('NI'): 0.1,
    v.X('AL'): 0.05,
    v.T: 1200,
    v.P: 101325
}

# 5. Calculate equilibrium
res = equilibrium(dbf, components, phases, conditions)
print(res)
```

### **Important Notes for Users:**
1.  **Phase Names:** TDB files use specific strings for phases (e.g., `BCC_A2`, `FCC_A1`, `LIQUID`). Always check the internal text of the `.tdb` file.
2.  **Vacancies ('VA'):** pyCalphad requires `'VA'` to be included in the components list for most assessments.
3.  **Reference States:** Most of these databases use **SGTE PURE5 (Unary)** reference states. Do not mix data from different databases unless you are sure they use the same reference state.
