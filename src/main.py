import os
import shutil

from gencontent import generate_page, generate_pages_recursive
from textnode import TextNode, TextType


def main():
    copy_contents("./static", "./public")
    generate_pages_recursive("content", "template.html", "public")

def copy_contents(source, destination):
    try:
        shutil.rmtree(destination, ignore_errors=False)
        os.mkdir(destination)
    except Exception as e:
        os.mkdir(destination)

    contents = os.listdir(source)

    for file in contents:
        if not os.path.isfile(f"{source}/{file}"):
            os.mkdir(f"{destination}/{file}")
            copy_contents(f"{source}/{file}", f"{destination}/{file}")
        else:
            shutil.copy(f"{source}/{file}", f"{destination}/{file}")



main()