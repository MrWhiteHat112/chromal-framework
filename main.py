import pandas as pd
from src.ml_core.schema import AlloyComposition
from src.ml_core.features import FeatureExtractor
from src.ml_core.predictor import AlloyPredictor
from src.ml_core.optimizer import AlloyOptimizer
import os

def main():
    print("=== ChromAL ML Core Prototype Execution ===\n")
    
    # 1. Load Data
    data_path = "data/dummy_data.csv"
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found.")
        return
    
    df = pd.read_csv(data_path)
    print(f"Loaded {len(df)} samples from {data_path}")
    
    # 2. Validation
    print("\nValidating compositions...")
    valid_rows = []
    for idx, row in df.iterrows():
        try:
            comp = AlloyComposition(Cr=row['Cr'], Fe=row['Fe'], Ni=row['Ni'], Al=row['Al'])
            comp.validate_sum()
            valid_rows.append(row)
        except ValueError as e:
            print(f"Row {idx} invalid: {e}")
    
    df_valid = pd.DataFrame(valid_rows)
    print(f"Validated {len(df_valid)} rows.")
    
    # 3. Feature Engineering
    print("\nExtracting metallurgical features...")
    fe = FeatureExtractor()
    X = fe.featurize_batch(df_valid[['Cr', 'Fe', 'Ni', 'Al']])
    y = df_valid['DBTT']
    print(f"Features extracted. Shape: {X.shape}")
    
    # 4. Training & Evaluation
    print("\nTraining surrogate models and evaluating (LOO-CV)...")
    predictor = AlloyPredictor()
    metrics = predictor.evaluate(X, y)
    print(f"Metrics (MAE): XGB={metrics['xgb']['mae']:.2f}, GPR={metrics['gpr']['mae']:.2f}")
    
    predictor.train(X, y)
    print("Models trained and saved.")
    
    # 5. Optimization (Suggestions)
    print("\nRunning Bayesian Optimization for new compositions...")
    optimizer = AlloyOptimizer(fe)
    # We pass the validated df (not features) to the optimizer as it handles fe internally/implicitly
    # in some versions, but here my optimizer takes raw compositions to train its own GP
    suggestions = optimizer.suggest_compositions(df_valid, target_col='DBTT', n_suggestions=3)
    
    print("\nTop 3 Suggested Compositions to minimize DBTT:")
    print(suggestions)
    
    # 6. Prediction on suggestions
    print("\nPredicting properties for suggestions...")
    X_sug = fe.featurize_batch(suggestions)
    results = predictor.predict(X_sug)
    
    for i, row in suggestions.iterrows():
        print(f"\nSuggestion {i+1}:")
        print(f"  Cr: {row['Cr']:.2f}%, Fe: {row['Fe']:.2f}%, Ni: {row['Ni']:.2f}%, Al: {row['Al']:.2f}%")
        print(f"  Predicted DBTT (XGB): {results['xgb'][i]:.2f}°C")
        print(f"  Predicted DBTT (GPR): {results['gpr_mean'][i]:.2f} ± {results['gpr_std'][i]:.2f}°C")

if __name__ == "__main__":
    main()
