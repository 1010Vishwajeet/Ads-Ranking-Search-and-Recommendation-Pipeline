
import xgboost as xgb
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import ndcg_score

class XGBoostRanker:
    def __init__(self, params=None, num_boost_round=100):
        self.params = params or {
            "objective": "rank:pairwise",
            "learning_rate": 0.1,
            "gamma": 1.0,
            "min_child_weight": 0.1,
            "max_depth": 6,
            "verbosity": 1,
        }
        self.num_boost_round = num_boost_round
        self.model = None

    def fit(self, X, y, group):
        dtrain = xgb.DMatrix(X, label=y)
        dtrain.set_group(group)
        self.model = xgb.train(self.params, dtrain, self.num_boost_round)

    def predict(self, X):
        dtest = xgb.DMatrix(X)
        return self.model.predict(dtest)

    def evaluate(self, X, y_true, group):
        y_pred = self.predict(X)
        start = 0
        ndcg_scores = []
        for g in group:
            end = start + g
            ndcg_scores.append(ndcg_score([y_true[start:end]], [y_pred[start:end]]))
            start = end
        return np.mean(ndcg_scores)
