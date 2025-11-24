from sklearn.model_selection import (
    train_test_split,
    cross_val_score,
    StratifiedKFold,
    KFold,
)
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.ensemble import GradientBoostingClassifier, GradientBoostingRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge
from sklearn.svm import SVC, SVR
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from xgboost import XGBClassifier, XGBRegressor
from lightgbm import LGBMClassifier, LGBMRegressor
import pandas as pd
import numpy as np
from typing import Dict, List, Optional
import pickle
from datetime import datetime
import math

class ModelTrainer:
    def __init__(self, problem_type: str):
        self.problem_type = problem_type
        self.models = self._get_models()
        self.results = []
        self.best_model = None
        
    def _get_models(self) -> Dict:
        """Get model library based on problem type"""
        if self.problem_type == "classification":
            return {
                "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
                "Gradient Boosting": GradientBoostingClassifier(random_state=42),
                "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
                "XGBoost": XGBClassifier(random_state=42, eval_metric='logloss'),
                "LightGBM": LGBMClassifier(random_state=42, verbose=-1),
                "K-Nearest Neighbors": KNeighborsClassifier(),
                "SVM": SVC(random_state=42, probability=True)
            }
        else:  # regression
            return {
                "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
                "Gradient Boosting": GradientBoostingRegressor(random_state=42),
                "Linear Regression": LinearRegression(),
                "Ridge Regression": Ridge(random_state=42),
                "XGBoost": XGBRegressor(random_state=42),
                "LightGBM": LGBMRegressor(random_state=42, verbose=-1),
                "K-Nearest Neighbors": KNeighborsRegressor(),
                "SVR": SVR()
            }
    
    def train_all_models(self, X: pd.DataFrame, y: pd.Series) -> List[Dict]:
        """Train all models and return results"""
        test_size = 0.2 if len(X) > 4 else 0.5
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        cv = self._get_cross_validator(y_train)

        for name, model in self.models.items():
            print(f"Training {name}...")
            try:
                if isinstance(model, (KNeighborsClassifier, KNeighborsRegressor)):
                    max_neighbors = max(1, len(X_train_scaled) - 1)
                    if max_neighbors < 1:
                        max_neighbors = 1
                    model.n_neighbors = min(model.n_neighbors, max_neighbors)

                # Train model
                model.fit(X_train_scaled, y_train)
                
                # Evaluate
                train_score = self._safe_score(model, X_train_scaled, y_train)
                test_score = self._safe_score(model, X_test_scaled, y_test)
                
                # Cross-validation
                if cv:
                    cv_scores = cross_val_score(
                        model, X_train_scaled, y_train, cv=cv
                    )
                    cv_mean = self._sanitize_scalar(cv_scores.mean())
                    cv_std = self._sanitize_scalar(cv_scores.std())
                else:
                    cv_mean = test_score if test_score is not None else train_score
                    cv_std = 0.0
                
                result = {
                    "model_name": name,
                    "train_score": train_score,
                    "test_score": test_score,
                    "cv_mean": cv_mean,
                    "cv_std": cv_std,
                    "trained_at": datetime.now().isoformat()
                }
                
                self.results.append(result)
                
            except Exception as e:
                print(f"Error training {name}: {str(e)}")
                continue
        
        # Select best model
        if self.results:
            self.best_model = max(
                self.results,
                key=lambda x: x['test_score']
                if x['test_score'] is not None
                else float("-inf")
            )
            if self.best_model['test_score'] is None:
                self.best_model = self.results[0]
        
        return self.results

    def _get_cross_validator(self, y_train: pd.Series):
        n_samples = len(y_train)
        if n_samples < 5:
            return None
        n_splits = min(5, n_samples)
        if n_splits < 2:
            return None
        if self.problem_type == "classification":
            return StratifiedKFold(
                n_splits=n_splits, shuffle=True, random_state=42
            )
        return KFold(n_splits=n_splits, shuffle=True, random_state=42)

    def _safe_score(self, model, X, y) -> Optional[float]:
        if len(y) < 2 and self.problem_type == "regression":
            return None
        try:
            score = model.score(X, y)
            return self._sanitize_scalar(score)
        except Exception:
            return None

    def _sanitize_scalar(self, value) -> Optional[float]:
        if value is None:
            return None
        if isinstance(value, (list, tuple, np.ndarray)):
            if len(value) == 0:
                return None
            value = float(value[0])
        try:
            value = float(value)
        except (TypeError, ValueError):
            return None
        if math.isfinite(value):
            return value
        return None
    
    def save_best_model(self, model_id: str, X: pd.DataFrame, y: pd.Series) -> str:
        """Save the best performing model"""
        if not self.best_model:
            raise ValueError("No models trained successfully")
            
        # Retrain best model on full dataset
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        best_model_name = self.best_model['model_name']
        model = self.models[best_model_name]
        model.fit(X_scaled, y)
        
        # Save model and scaler
        model_path = f"storage/models/{model_id}.pkl"
        with open(model_path, 'wb') as f:
            pickle.dump({'model': model, 'scaler': scaler}, f)
        
        return model_path
