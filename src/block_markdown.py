from enum import Enum

from htmlnode import HTMLNode
from inline_markdown import text_to_textnodes
from parentnode import ParentNode
from textnode import text_node_to_html_node, TextNode, TextType


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown):
    blocks = []
    lines = markdown.split("\n\n")
    for line in lines:
        line = line.strip()
        if line != "":
            blocks.append(line)

    return blocks

def block_to_block_type(markdown_block):
    markdown_lines = markdown_block.split("\n")

    if markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    elif markdown_lines[0] == "```" and markdown_lines[-1] == "```":
        return BlockType.CODE
    elif markdown_block[0] == ">":
        for line in markdown_lines:
            if line[0] != ">":
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    elif markdown_block[:2] == "- ":
        for line in markdown_lines:
            if line[:2] != "- ":
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    elif markdown_lines[0].startswith("1. "):
        i = 1
        for line in markdown_lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1

        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    nodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            nodes.append(ParentNode(tag="p", children=text_to_children(block)))
        elif block_type == BlockType.HEADING:
            hashtags = block[0:block.index(" ")]
            num = hashtags.count("#")
            nodes.append(ParentNode(tag=f"h{num}", children=text_to_children(block[block.index(" ") + 1:])))
        elif block_type == BlockType.CODE:
            content = block[4:-3]
            node = TextNode(text=content, text_type=TextType.TEXT)
            node = text_node_to_html_node(node)
            code_node = ParentNode(tag="code", children=[node])
            nodes.append(ParentNode(tag="pre", children=[code_node]))
        elif block_type == BlockType.QUOTE:
            full_string = ""
            for line in block.split("\n"):
                full_string += f"\n{line.lstrip(">").strip()}"
            full_string = full_string.strip()
            nodes.append(ParentNode(tag="blockquote", children=text_to_children(full_string)))
        elif block_type == BlockType.UNORDERED_LIST:
            parent_nodes =[]
            for line in block.split("\n"):
                line = line[2:]
                inline_children = text_to_children(line)
                parent_nodes.append(ParentNode(tag="li", children=inline_children))
            nodes.append(ParentNode("ul", parent_nodes))
        elif block_type == BlockType.ORDERED_LIST:
            parent_nodes = []
            for line in block.split("\n"):
                line = line[line.index(" ") + 1:]
                inline_children = text_to_children(line)
                parent_nodes.append(ParentNode(tag="li", children=inline_children))
            nodes.append(ParentNode("ol", parent_nodes))

    return ParentNode(tag="div", children=nodes)

def text_to_children(text):
    nodes = []
    textnodes = text_to_textnodes(text)
    for node in textnodes:
        nodes.append(text_node_to_html_node(node))

    return nodes
