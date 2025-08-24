
import unittest
from unittest.mock import patch, MagicMock
from kafka import KafkaProducer
import producer

class TestProducer(unittest.TestCase):

    @patch('producer.KafkaProducer')
    def test_produce_message(self, MockKafkaProducer):
        mock_producer_instance = MockKafkaProducer.return_value
        mock_send = mock_producer_instance.send

        topic = 'test-topic'
        message = {'user_id': '123', 'query': 'sneakers'}
        producer.produce_message(topic, message)

        mock_send.assert_called_once_with(topic, value=message)
        mock_producer_instance.flush.assert_called_once()

if __name__ == '__main__':
    unittest.main()
