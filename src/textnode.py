from enum import Enum
from htmlnode import *

class TextType(Enum):
    PLAIN = None
    BOLD = "b"
    ITALIC = "i"
    CODE = "code"
    LINK = "a"
    IMAGE = "img"

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: 'TextNode') -> bool:
        return ((self.text == other.text) and 
                (self.text_type == other.text_type) and 
                (self.url == other.url))

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type not in TextType:
        raise ValueError("unrecognised text type")
    if text_node.text_type == TextType.IMAGE:
        if text_node.url is None:
            raise ValueError("image without source")
        return LeafNode(text_node.text_type, "", {"src": text_node.url, "alt": text_node.text})
    if text_node.text_type == TextType.LINK:
        if text_node.url is None:
            raise ValueError("link without URL")
        return LeafNode(text_node.text_type, text_node.text, {"href": text_node.url})
    return LeafNode(text_node.text_type.value, text_node.text)