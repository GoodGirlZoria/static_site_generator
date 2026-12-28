import re, os
from blockprocessing import markdown_to_html_node
from htmlnode import *

def extract_title(mk: str) -> str:
    temp_mk = "\n" + mk + "\n"
    headers = re.findall(r"\n\#\ (.*?)\n", temp_mk)
    if len(headers) < 1:
        raise Exception("website has no title")
    return headers[0]

def get_contens(filepath: str) -> str:
    with open(filepath) as f:
        return f.read()

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown = get_contens(from_path)
    template = get_contens(template_path)
    node = markdown_to_html_node(markdown)
    content = node.to_html()
    title = extract_title(markdown)
    result = template.replace("{{ Title }}", title)
    result = result.replace("{{ Content }}", content)
    result = result.replace("href=\"/", f"href = \"{basepath}")
    result = result.replace("src=\"/", f"src = \"{basepath}")
    with open(dest_path, "w") as dest:
        print(result, file = dest)

def generate_pages_recursive(from_dir_path: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    if not os.path.exists(from_dir_path):
        raise Exception(f"source \"{from_dir_path}\" does not exist")
    source_contents: list[str] = os.listdir(from_dir_path)
    for path in source_contents:
        full_from_path = os.path.join(from_dir_path, path)
        if os.path.isfile(full_from_path):
            split_path = path.split(".")
            dest_path = split_path[0] + ".html"
            full_dest_path = os.path.join(dest_dir_path, dest_path)
            generate_page(full_from_path, template_path, full_dest_path, basepath)
        else:
            full_dest_path = os.path.join(dest_dir_path, path)
            os.mkdir(full_dest_path)
            generate_pages_recursive(full_from_path, template_path, full_dest_path, basepath)