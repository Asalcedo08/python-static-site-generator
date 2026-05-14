from enum import Enum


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
