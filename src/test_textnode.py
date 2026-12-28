import unittest
from constants import *
from textnode import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
        self.assertNotEqual(node, node2)
        self.assertEqual(str(node), "TextNode(This is a text node, b, None)")
        self.assertEqual(str(node2), "TextNode(This is some anchor text, a, https://www.boot.dev)")

    def test_text(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_error(self):
        error_node_type = TextNode("This should throw an error", "FuckItUpJamesBondStyle")
        error_node_img = TextNode("This should throw an error", TextType.IMAGE)
        error_node_url = TextNode("This should throw an error", TextType.LINK)
        self.assertRaisesRegex(ValueError, "unrecognised text type", lambda: text_node_to_html_node(error_node_type))
        self.assertRaisesRegex(ValueError, "image without source", lambda: text_node_to_html_node(error_node_img))
        self.assertRaisesRegex(ValueError, "link without URL", lambda: text_node_to_html_node(error_node_url))


if __name__ == "__main__":
    unittest.main()