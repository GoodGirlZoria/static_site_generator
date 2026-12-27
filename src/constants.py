from textnode import TextType

DELIMITERS: dict[str:TextType] = {
    "**": TextType.BOLD,
    "_": TextType.ITALIC,
    "`": TextType.CODE
}