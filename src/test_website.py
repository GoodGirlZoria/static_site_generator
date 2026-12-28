import unittest
from website import *


class TestWebsiteGeneration(unittest.TestCase):
    def test_title(self):
        mk1 = "# Hello"
        mk2 = "akjskfdhb;\n# Hello"
        mk3 = "## Hello"
        mk4 = "Hello"
        target = "Hello"
        self.assertEqual(target, extract_title(mk1))
        self.assertEqual(target, extract_title(mk2))
        self.assertRaises(Exception, lambda: extract_title(mk3))
        self.assertRaises(Exception, lambda: extract_title(mk4))