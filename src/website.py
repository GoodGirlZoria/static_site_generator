import re, os, shutil
from blockprocessing import markdown_to_html_node
from htmlnode import *

def extract_title(mk: str):
    temp_mk = "\n" + mk + "\n"
    headers = re.findall(r"\n\#\ (.*?)\n", temp_mk)
    if len(headers) < 1:
        raise Exception("website has no title")
    return headers[0]

def get_contens(filepath):
    with open(filepath) as f:
        return f.read()

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown = get_contens(from_path)
    template = get_contens(template_path)
    node = markdown_to_html_node(markdown)
    content = node.to_html()
    title = extract_title(markdown)
    result = template.replace("{{ Title }}", title)
    result = result.replace("{{ Content }}", content)
    with open(dest_path, "w") as dest:
        print(result, file = dest)