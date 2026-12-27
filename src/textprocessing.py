import re
from constants import *
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN or node.text.find(delimiter) == -1:
            new_nodes.append(node)
            continue
        nodes_to_add: list[TextNode] = []
        text: str = node.text
        closed: bool = True
        while text.find(delimiter) != -1:
            closed = not closed
            split_text: list[str] = text.split(delimiter, 1)
            text = split_text[1]
            if split_text[0] != "":
                if not closed:
                    nodes_to_add.append(TextNode(split_text[0], TextType.PLAIN))
                else:
                    nodes_to_add.append(TextNode(split_text[0], text_type))
            if text.find(delimiter) == -1:
                if closed:
                    if text != "":
                        nodes_to_add.append(TextNode(text, TextType.PLAIN))
                else:
                    raise Exception(f"invalid markdown syntax: \"{node.text}\" contains no closing {delimiter}")
        new_nodes.extend(nodes_to_add)
    return new_nodes

def extract_markdown_images(text: str) -> list[tuple[str]]:
    matches: list[tuple[str]] = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

def extract_markdown_links(text: str) -> list[tuple[str]]:
    matches: list[tuple[str]] = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        extracted: list[tuple[str]] = extract_markdown_images(node.text)
        if node.text_type != TextType.PLAIN or len(extracted) == 0:
            new_nodes.append(node)
            continue
        nodes_to_add: list[TextNode] = []
        text: str = node.text
        for tup in extracted:
            splitter: str = f"![{tup[0]}]({tup[1]})"
            split_text = text.split(splitter)
            if split_text[0] != "":
                nodes_to_add.append(TextNode(split_text[0], TextType.PLAIN))
            nodes_to_add.append(TextNode(tup[0], TextType.IMAGE, tup[1]))
            text = split_text[1]
        if text != "":
            nodes_to_add.append(TextNode(text, TextType.PLAIN))
        new_nodes.extend(nodes_to_add)
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        extracted: list[tuple[str]] = extract_markdown_links(node.text)
        if node.text_type != TextType.PLAIN or len(extracted) == 0:
            new_nodes.append(node)
            continue
        nodes_to_add: list[TextNode] = []
        text: str = node.text
        for tup in extracted:
            splitter: str = f"[{tup[0]}]({tup[1]})"
            split_text = text.split(splitter)
            if split_text[0] != "":
                nodes_to_add.append(TextNode(split_text[0], TextType.PLAIN))
            nodes_to_add.append(TextNode(tup[0], TextType.LINK, tup[1]))
            text = split_text[1]
        if text != "":
            nodes_to_add.append(TextNode(text, TextType.PLAIN))
        new_nodes.extend(nodes_to_add)
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    base = TextNode(text, TextType.PLAIN)
    result = split_nodes_image([base])
    result = split_nodes_link(result)
    for key in DELIMITERS:
        result = split_nodes_delimiter(result, key, DELIMITERS[key])
    return result
            