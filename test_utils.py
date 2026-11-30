import unittest

from utils import escape_topic_level


class EscapeTopicLevelTest(unittest.TestCase):
    def test_plain_values_are_unchanged(self):
        self.assertEqual(escape_topic_level("1234:abc-5"), "1234:abc-5")
        self.assertEqual(escape_topic_level(""), "")

    def test_slash_does_not_split_levels(self):
        self.assertEqual(escape_topic_level("50/325"), "50%2F325")
        self.assertNotIn("/", escape_topic_level("a/b/c"))


if __name__ == "__main__":
    unittest.main()
