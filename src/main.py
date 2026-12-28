import sys
from startup import *
from website import generate_pages_recursive

def main():
    if len(sys.argv) < 1:
        basepath = "/"
    else:
        basepath = sys.argv[1]
    setup_public(destination = "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)
if __name__ == "__main__":
    main()