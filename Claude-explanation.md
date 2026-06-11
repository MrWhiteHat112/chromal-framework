Here's a comprehensive breakdown of both frameworks for predicting optimal Cr-based superalloy composition to minimize the DBTT to 0–10°C.

---

## Framework 1: Synthetic Dataset Prediction

This approach generates a large artificial dataset by simulating alloy compositions and their predicted DBTT values, then trains ML models on this data to find optimal compositions.

**Why use it?** Experimental data for superalloys is scarce and expensive. Synthetic data fills this gap by using physics-based rules, domain knowledge, and statistical sampling to create thousands of virtual data points.

**Steps:**
1. Define the composition space — ranges for Cr, W, Mo, Re, Ta, C, N, etc.
2. Use thermodynamic models (CALPHAD/Thermo-Calc) or empirical rules to assign DBTT values
3. Add controlled noise to mimic experimental scatter
4. Train ML models on this dataset
5. Validate with any real experimental points you have

**Best ML models for this framework:**

- **Gradient Boosting (XGBoost / LightGBM)** — handles tabular composition data extremely well; gives feature importance (which elements matter most)
- **Random Forest** — robust, interpretable, good baseline
- **Neural Network (MLP)** — works well when synthetic dataset is large (>5,000 points)
- **Gaussian Process Regression (GPR)** — excellent for small datasets; gives uncertainty estimates (critical for alloy design)

---

## Framework 2: Genetic Algorithm (GA) Prediction

GA mimics biological evolution to search the vast composition space for the optimal alloy. It pairs a surrogate ML model (trained on known data) with an evolutionary optimizer.

**Why use it?** The composition space is enormous (10+ elements, continuous ranges). GA efficiently explores this space without brute-force enumeration.

**Steps:**
1. Train a surrogate ML model (XGBoost or GPR) on experimental/synthetic DBTT data
2. Encode alloy compositions as "chromosomes" (numerical vectors)
3. Evaluate fitness = how close DBTT is to 0–10°C range
4. Apply selection → crossover → mutation over many generations
5. Output: top candidate compositions

**Best ML models for this framework:**

- **XGBoost / LightGBM** as the surrogate (fast inference, needed for thousands of GA evaluations)
- **GPR (Gaussian Process)** — ideal surrogate when data is small; uncertainty helps GA avoid over-exploitation
- **Deep Neural Network** — if you have >1,000 real data points

---

Now here's a visual map of both pipelines:---

## Which models to use and how

**For Framework 1 (synthetic data):**

Start with XGBoost. Your input features are elemental weight percentages (Cr%, W%, Mo%, Re%, Ta%, C%, N%, etc.) and your output is DBTT in °C. Use `sklearn` or `xgboost` in Python. Train on ~80% of synthetic data, validate on 20%, then check that predictions near the 0–10°C range are accurate. Feature importance plots will tell you which elements most strongly influence DBTT — this is scientifically valuable.

Add GPR alongside XGBoost. GPR gives you a confidence interval on every prediction, which is essential when recommending compositions for experimental validation. Use `sklearn.gaussian_process.GaussianProcessRegressor` with a Matérn or RBF kernel.

**For Framework 2 (GA):**

Use `DEAP` (Python library for evolutionary algorithms) or `pymoo` for the GA engine. The surrogate model from Framework 1 acts as the evaluation function inside the GA loop. Each "individual" in the GA population is a composition vector, e.g. `[Cr=25%, W=2%, Mo=1.5%, Re=0.5%, ...]`. The fitness function penalizes compositions whose predicted DBTT falls outside 0–10°C. After 100–300 generations, the GA converges on a Pareto front of candidate compositions.

**Key constraint to enforce:** All element percentages must sum to 100%, and each must stay within physically meaningful bounds. Encode this as a constraint in the GA to avoid generating impossible alloys.

**Validation step:** Once the GA outputs top candidates, run them through CALPHAD (Thermo-Calc/JMatPro) to verify phase stability and manufacturability before any physical synthesis.

Click any node in the diagram above to explore specific subtopics further.
