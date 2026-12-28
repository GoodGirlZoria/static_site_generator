from constants import *

class HTMLNode():
    def __init__(self, tag: str | None = None, value: str | None = None, children: list['HTMLNode'] | None = None, props: dict[str:str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        result = ""
        if self.props is not None and len(self.props) > 0:
            for key in self.props:
                result += f" {key}=\"{self.props[key]}\""
        return result

    def __repr__(self) -> str:
        return f"HTMLNode(\ntag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props_to_html()})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict[str: str] | None = None) -> None:
        super().__init__(tag = tag, value = value, props = props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("No value in leaf node")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, children: list[HTMLNode], props: dict[str: str] | None = None) -> None:
        super().__init__(tag = tag, children = children, props = props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("No tag in parent node")
        if self.children is None: 
            raise ValueError("Childless parent node")
        result = f"\n<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            result += child.to_html()
        result += f"</{self.tag}>"
        return result