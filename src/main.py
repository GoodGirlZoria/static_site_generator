from textnode import *
from textprocessing import *

def main():
    dummy = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(dummy)
    node = TextNode("This is **some fucked shit_", TextType.PLAIN)
    result = split_nodes_delimiter([node], "**", TextType.BOLD)
    print(result)

if __name__ == "__main__":
    main()