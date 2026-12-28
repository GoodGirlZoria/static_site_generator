import re
from constants import *
from textnode import *
from textprocessing import *

def markdown_to_blocks(text: str) -> list[str]:
    blocks = text.split("\n\n")
    result: list[str] = []
    for block in blocks:
        new_block = block.strip(" \n")
        if new_block != "":
            result.append(new_block)
    return result

def block_to_block_type(text: str) -> BlockType:
    if re.match(r"\#{1,6} ", text) is not None:
        return BlockType.HEADING
    if text.startswith("```\n") and text.endswith("\n```"):
        return BlockType.CODE
    if text.startswith(">"):
        temp = text.split("\n")
        comp = True
        for line in temp:
            if not line.startswith(">"):
                comp = False
                break
        if comp:
            return BlockType.QUOTE
    if text.startswith("- "):
        temp = text.split("\n")
        comp = True
        for line in temp:
            if not line.startswith("- "):
                comp = False
                break
        if comp:
            return BlockType.UNORDERED_LIST
    if text.startswith("1. "):
        temp = text.split("\n")
        comp = True
        for i in range(len(temp)):
            if not temp[i].startswith(f"{i + 1}. "):
                comp = False
                break
        if comp:
            return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(text: str) -> ParentNode:
    blocks = markdown_to_blocks(text)
    parents: list[ParentNode] = []
    for block in blocks:
        tup: tuple[str] = block_tagger(block)
        new_text, tag = tup[0], tup[1]
        if tag == "pre":
            new_text = "<code>" + new_text + "</code>"
            children = [LeafNode(None, new_text)]
        else:
            children = text_to_children(new_text)
        parents.append(ParentNode(tag, children))
    return ParentNode("div", parents)

def block_tagger(text: str) -> tuple[str, str]:
    type = block_to_block_type(text)
    if type == BlockType.PARAGRAPH:
        new_text = text.strip()
        new_text = new_text.replace("\n", " ")
        tag = "p"
    if type == BlockType.QUOTE:
        new_text = text.lstrip(">")
        new_text = new_text.strip()
        new_text = re.sub(r"\n> +", "\n", new_text)
        tag = "blockquote"
    if type == BlockType.CODE:
        new_text = text.removeprefix("```\n")
        new_text = new_text.removesuffix("```")
        tag = "pre"
    if type == BlockType.HEADING:
        order = len(re.match(r"\#{1,6}", text)[0])
        new_text = text.lstrip("#")
        new_text = new_text.strip()
        tag = f"h{order}"
    if type == BlockType.UNORDERED_LIST:
        new_text = text.removeprefix("- ")
        new_text = "<li>" + new_text + "</li>"
        new_text = new_text.replace("\n- ", "</li>\n<li>")
        tag ="ul"
    if type == BlockType.ORDERED_LIST:
        new_text = text.removeprefix("1. ")
        new_text = "<li>" + new_text + "</li>"
        new_text = re.sub(r"\n\d+\. ", "</li>\n<li>", new_text)
        tag = "ol"
    return (new_text, tag)

def text_to_children(text: str) -> list[LeafNode]:
    children: list[LeafNode] = []
    split_text: list[TextNode] = text_to_textnodes(text)
    for node in split_text:
        children.append(text_node_to_html_node(node))
    return children