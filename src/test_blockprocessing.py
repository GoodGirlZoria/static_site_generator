import unittest
from constants import *
from textnode import *
from blockprocessing import *


class TestBlockProcessing(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_ol(self):
        block1 = "1. this\n2. is\n3. an\n4. ordered\n5. list"
        block2 = "1. and\n2. this\n3. is\n4.not"
        block3 = "1. and\n2. this\n4. is\n5. not"
        block4 = "2. and\n3. this\n4. is\n5. not"
        self.assertEqual(block_to_block_type(block1), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type(block2), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block4), BlockType.PARAGRAPH)

    def test_head(self):
        block1 = "# Heading"
        block2 = "###### Heading"
        block3 = "Not Heading"
        block4 = "#Not Heading"
        block5 = "########### Not Heading"
        self.assertEqual(block_to_block_type(block1), BlockType.HEADING)
        self.assertEqual(block_to_block_type(block2), BlockType.HEADING)
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block4), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block5), BlockType.PARAGRAPH)

    def test_code(self):
        block1 = "```\ncodeblock\n```"
        block2 = "```not codeblock"
        block3 = "not codeblock```"
        block4 = "`'`not codeblock'``"
        self.assertEqual(block_to_block_type(block1), BlockType.CODE)
        self.assertEqual(block_to_block_type(block2), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block4), BlockType.PARAGRAPH)

    def test_quote(self):
        block1 = ">this is a quote"
        block2 = "> so >is\n>this"
        block3 = "> this\nisn't"
        block4 = "neither\n> is\n> this"
        self.assertEqual(block_to_block_type(block1), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(block2), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block4), BlockType.PARAGRAPH)

    def test_unordered_list(self):
        block1 = "- this\n- is\n- an\n- ordered\n- list"
        block2 = "- this\n- is\nnot"
        block3 = "- neither\n-is\n- this"
        self.assertEqual(block_to_block_type(block1), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type(block2), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(block3), BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
    def test_lists(self):
        md = """
1. this
2. is
3. an **ordered** list

and

- this
- is
- an _unordered_ one
"""
        target = "<div><ol><li>this</li>\n<li>is</li>\n<li>an <b>ordered</b> list</li></ol><p>and</p><ul><li>this</li>\n<li>is</li>\n<li>an <i>unordered</i> one</li></ul></div>"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, target)

    def test_quote(self):
        md = """
> this
> is
> a
> block quote
"""
        target = "<div><blockquote>this\nis\na\nblock quote</blockquote></div>"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, target)

    def test_heading(self):
        md = """
# Heading 1

## Heading 2

### Heading 3

#### Heading 4

##### Heading 5

###### Heading 6
"""
        target = "<div><h1>Heading 1</h1><h2>Heading 2</h2><h3>Heading 3</h3><h4>Heading 4</h4><h5>Heading 5</h5><h6>Heading 6</h6></div>"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, target)
        
if __name__ == "__main__":
    unittest.main()