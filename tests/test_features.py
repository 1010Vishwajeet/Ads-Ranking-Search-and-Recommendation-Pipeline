import unittest
from src.feature_engineering.sql_feature_transform import transform_sql_features
from src.feature_engineering.java_feature_simulation import simulate_java_features

class TestFeatureEngineering(unittest.TestCase):

    def test_transform_sql_features(self):
        input_data = {"user_id": 123, "clicks": 5, "views": 10}
        transformed = transform_sql_features(input_data)
        self.assertIn("click_through_rate", transformed)
        self.assertAlmostEqual(transformed["click_through_rate"], 0.5)

    def test_simulate_java_features(self):
        input_data = {"device": "android", "latency_ms": 100}
        simulated = simulate_java_features(input_data)
        self.assertIn("device_android_flag", simulated)
        self.assertEqual(simulated["device_android_flag"], 1)

if __name__ == "__main__":
    unittest.main()
