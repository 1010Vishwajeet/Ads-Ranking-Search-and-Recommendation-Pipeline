
import unittest
from unittest.mock import patch, MagicMock
from search_recommendation import run_pipeline

class TestEndToEndPipeline(unittest.TestCase):
    @patch('search_recommendation.KafkaConsumer')
    @patch('search_recommendation.LightGBMRanker')
    @patch('search_recommendation.Redis')
    def test_pipeline_success(self, mock_redis, mock_ranker, mock_consumer):
        # Mock Kafka data
        mock_consumer.return_value.__iter__.return_value = [
            {'user_id': 1, 'query': 'shoes', 'features': [0.3, 0.6, 0.1]}
        ]
        # Mock model predictions
        mock_model = MagicMock()
        mock_model.rank.return_value = [{'item_id': 42, 'score': 0.87}]
        mock_ranker.return_value = mock_model

        # Run pipeline and assert no exceptions
        try:
            run_pipeline()
            success = True
        except Exception as e:
            success = False
        self.assertTrue(success)

if __name__ == '__main__':
    unittest.main()
