
import unittest
from kafka.consumer import consume_messages

class TestConsumer(unittest.TestCase):

    def test_consume_messages_returns_list(self):
        result = consume_messages(topic="ads-topic", bootstrap_servers="localhost:9092", group_id="test-group")
        self.assertIsInstance(result, list)

    def test_consume_messages_not_empty(self):
        result = consume_messages(topic="ads-topic", bootstrap_servers="localhost:9092", group_id="test-group")
        self.assertTrue(len(result) > 0)

if __name__ == '__main__':
    unittest.main()
