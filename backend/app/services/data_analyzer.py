import pandas as pd
import numpy as np
from typing import Dict, Any, List
from sklearn.preprocessing import LabelEncoder

class DataAnalyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.analysis_results = {}
    
    def analyze(self, target_column: str) -> Dict[str, Any]:
        """Complete data analysis"""
        return {
            "basic_info": self._get_basic_info(),
            "missing_values": self._analyze_missing_values(),
            "target_analysis": self._analyze_target(target_column),
            "problem_type": self._detect_problem_type(target_column),
            "feature_types": self._classify_features(target_column),
            "correlations": self._calculate_correlations(target_column),
            "recommendations": self._generate_recommendations(target_column)
        }
    
    def _get_basic_info(self) -> Dict:
        return {
            "rows": len(self.df),
            "columns": len(self.df.columns),
            "memory_usage": self.df.memory_usage(deep=True).sum() / 1024**2,  # MB
            "dtypes": self.df.dtypes.astype(str).to_dict()
        }
    
    def _analyze_missing_values(self) -> Dict:
        missing = self.df.isnull().sum()
        return {
            "total_missing": int(missing.sum()),
            "by_column": missing[missing > 0].to_dict(),
            "percentage": (missing / len(self.df) * 100).to_dict()
        }
    
    def _detect_problem_type(self, target_column: str) -> str:
        """Detect if regression or classification"""
        target = self.df[target_column]
        unique_ratio = len(target.unique()) / len(target)
        
        if target.dtype in ['object', 'category']:
            return "classification"
        elif unique_ratio < 0.05 and len(target.unique()) < 20:
            return "classification"
        else:
            return "regression"
    
    def _classify_features(self, target_column: str) -> Dict:
        """Classify columns as numerical/categorical"""
        features = [col for col in self.df.columns if col != target_column]
        numerical = self.df[features].select_dtypes(include=[np.number]).columns.tolist()
        categorical = self.df[features].select_dtypes(include=['object', 'category']).columns.tolist()
        
        return {
            "numerical": numerical,
            "categorical": categorical
        }
    
    def _analyze_target(self, target_column: str) -> Dict:
        """Analyze target variable"""
        target = self.df[target_column]
        analysis = {
            "name": target_column,
            "dtype": str(target.dtype),
            "unique_values": int(target.nunique()),
            "missing": int(target.isnull().sum())
        }
        
        if target.dtype in [np.number]:
            analysis.update({
                "mean": float(target.mean()),
                "median": float(target.median()),
                "std": float(target.std()),
                "min": float(target.min()),
                "max": float(target.max())
            })
        else:
            analysis["value_counts"] = target.value_counts().to_dict()
        
        return analysis
    
    def _calculate_correlations(self, target_column: str) -> Dict:
        """Calculate feature correlations with target"""
        numeric_df = self.df.select_dtypes(include=[np.number])
        if target_column in numeric_df.columns:
            corr = numeric_df.corr()[target_column].drop(target_column)
            return corr.abs().sort_values(ascending=False).to_dict()
        return {}
    
    def _generate_recommendations(self, target_column: str) -> List[str]:
        """Generate preprocessing recommendations"""
        recommendations = []
        
        missing = self.df.isnull().sum()
        if missing.sum() > 0:
            recommendations.append(f"Handle {missing.sum()} missing values")
        
        categorical = self.df.select_dtypes(include=['object', 'category']).columns
        if len(categorical) > 0:
            recommendations.append(f"Encode {len(categorical)} categorical features")
        
        problem_type = self._detect_problem_type(target_column)
        recommendations.append(f"Problem detected: {problem_type}")
        
        return recommendations
