from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, children=children, props=props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("all parent nodes must have tags")
        if self.children == None:
            raise ValueError("all parent nodes must have children")
        else:
            full_string = ""
            for child in self.children:
                full_string += f"<{self.tag}>{child.to_html()}</{self.tag}>"
            return full_string