
import lightgbm as lgb
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split

class LightGBMRanker:
    def __init__(self, model_path="lightgbm_model.txt"):
        self.model_path = model_path
        self.model = None

    def train(self, data: pd.DataFrame, group_col="group", label_col="label"):
        X = data.drop(columns=[label_col, group_col])
        y = data[label_col]
        group = data[group_col].value_counts(sort=False).sort_index().values

        train_data = lgb.Dataset(X, label=y, group=group)
        params = {
            "objective": "lambdarank",
            "metric": "ndcg",
            "ndcg_eval_at": [1, 3, 5],
            "learning_rate": 0.05,
            "num_leaves": 31,
            "min_data_in_leaf": 20
        }

        self.model = lgb.train(params, train_data, num_boost_round=100)
        self.model.save_model(self.model_path)

    def load(self):
        self.model = lgb.Booster(model_file=self.model_path)

    def predict(self, data: pd.DataFrame):
        if self.model is None:
            raise ValueError("Model not loaded. Call load() or train() first.")
        return self.model.predict(data)

    def save(self):
        if self.model:
            self.model.save_model(self.model_path)
