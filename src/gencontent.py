import os
import pathlib

from block_markdown import markdown_to_html_node
def extract_title(markdown):
    markdown_lines = markdown.split("\n")
    for markdown_line in markdown_lines:
        if markdown_line[:2] == "# ":
            return markdown_line[2:].strip()
    raise Exception("Markdown should contain a header line")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as f:
        template = f.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)

    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)

    if dest_dir != "" and not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    with open(dest_path, "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path, template_path, dest_dir_path, basepath):
    files = os.listdir(dir_path)
    for file in files:
        if os.path.isdir(os.path.join(dir_path, file)):
            generate_pages_recursive(os.path.join(dir_path, file), template_path, os.path.join(dest_dir_path, file), basepath)
        else:
            generate_page(os.path.join(dir_path, file), template_path, os.path.join(dest_dir_path, pathlib.Path(file).with_suffix(".html")), basepath)