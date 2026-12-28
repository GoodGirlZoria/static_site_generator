from enum import Enum

class TextType(Enum):
    PLAIN = None
    BOLD = "b"
    ITALIC = "i"
    CODE = "code"
    LINK = "a"
    IMAGE = "img"

class BlockType(Enum):
    PARAGRAPH = "p"
    HEADING = "h"
    CODE = "code"
    QUOTE = "blockquote"
    UNORDERED_LIST = "ul"
    ORDERED_LIST = "ol"


DELIMITERS: dict[str:TextType] = {
    "**": TextType.BOLD,
    "_": TextType.ITALIC,
    "`": TextType.CODE
}