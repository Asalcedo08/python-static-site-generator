import unittest

from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_props1(self):
        props = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(props.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_props2(self):
        props = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"})
        self.assertNotEqual(props.props_to_html(), 'href= "https://www.google.com" target="_blank"')

    def test_props3(self):
        props = HTMLNode()
        self.assertEqual(props.props_to_html(), '')