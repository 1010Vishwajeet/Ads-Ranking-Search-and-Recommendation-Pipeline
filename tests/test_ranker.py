import unittest
from src.rankers.lightgbm_ranker import LightGBMRanker
from src.rankers.xgboost_ranker import XGBoostRanker
import pandas as pd

class TestRankers(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            'feature1': [0.1, 0.2, 0.3],
            'feature2': [1, 2, 3],
            'label': [1, 0, 1]
        })
        self.features = ['feature1', 'feature2']
        self.label = 'label'

    def test_lightgbm_training(self):
        ranker = LightGBMRanker()
        ranker.train(self.df, self.features, self.label)
        preds = ranker.predict(self.df[self.features])
        self.assertEqual(len(preds), len(self.df))

    def test_xgboost_training(self):
        ranker = XGBoostRanker()
        ranker.train(self.df, self.features, self.label)
        preds = ranker.predict(self.df[self.features])
        self.assertEqual(len(preds), len(self.df))

if __name__ == '__main__':
    unittest.main()
