import xgboost as xgb
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, ConstantKernel as C
from sklearn.model_selection import LeaveOneOut
from sklearn.metrics import mean_absolute_error, r2_score
import pandas as pd
import numpy as np
import joblib
import os

class AlloyPredictor:
    def __init__(self, model_dir="models"):
        self.model_dir = model_dir
        os.makedirs(model_dir, exist_ok=True)
        self.xgb_model = xgb.XGBRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=3,
            random_state=42
        )
        # Matern kernel is good for physical properties as it's less smooth than RBF
        kernel = C(1.0, (1e-3, 1e3)) * Matern(length_scale=1.0, length_scale_bounds=(1e-2, 1e2), nu=1.5)
        self.gpr_model = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10, alpha=0.1, random_state=42)
        
    def train(self, X: pd.DataFrame, y: pd.Series):
        """
        Trains both models on the provided features and targets.
        """
        self.xgb_model.fit(X, y)
        self.gpr_model.fit(X, y)
        
        # Save models
        joblib.dump(self.xgb_model, os.path.join(self.model_dir, "xgb_model.joblib"))
        joblib.dump(self.gpr_model, os.path.join(self.model_dir, "gpr_model.joblib"))
        
        # Feature names
        self.feature_names = X.columns.tolist()
        joblib.dump(self.feature_names, os.path.join(self.model_dir, "feature_names.joblib"))

    def predict(self, X: pd.DataFrame):
        """
        Returns predictions from XGBoost and GPR (with uncertainty).
        """
        xgb_preds = self.xgb_model.predict(X)
        gpr_preds, gpr_std = self.gpr_model.predict(X, return_std=True)
        
        return {
            "xgb": xgb_preds,
            "gpr_mean": gpr_preds,
            "gpr_std": gpr_std
        }

    def evaluate(self, X: pd.DataFrame, y: pd.Series):
        """
        Evaluates models using Leave-One-Out Cross-Validation.
        """
        loo = LeaveOneOut()
        y_true = []
        y_pred_xgb = []
        y_pred_gpr = []
        
        for train_index, test_index in loo.split(X):
            X_train, X_test = X.iloc[train_index], X.iloc[test_index]
            y_train, y_test = y.iloc[train_index], y.iloc[test_index]
            
            # Temporary models for CV
            temp_xgb = xgb.XGBRegressor(n_estimators=50, random_state=42)
            temp_gpr = GaussianProcessRegressor(alpha=0.1, random_state=42)
            
            temp_xgb.fit(X_train, y_train)
            temp_gpr.fit(X_train, y_train)
            
            y_true.append(y_test.values[0])
            y_pred_xgb.append(temp_xgb.predict(X_test)[0])
            y_pred_gpr.append(temp_gpr.predict(X_test)[0])
            
        metrics = {
            "xgb": {
                "mae": mean_absolute_error(y_true, y_pred_xgb),
                "r2": r2_score(y_true, y_pred_xgb)
            },
            "gpr": {
                "mae": mean_absolute_error(y_true, y_pred_gpr),
                "r2": r2_score(y_true, y_pred_gpr)
            }
        }
        return metrics

    @classmethod
    def load(cls, model_dir="models"):
        predictor = cls(model_dir)
        predictor.xgb_model = joblib.load(os.path.join(model_dir, "xgb_model.joblib"))
        predictor.gpr_model = joblib.load(os.path.join(model_dir, "gpr_model.joblib"))
        predictor.feature_names = joblib.load(os.path.join(model_dir, "feature_names.joblib"))
        return predictor
