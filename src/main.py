from startup import *
from website import generate_page

def main():
    setup_public()
    generate_page('content/index.md', 'template.html', 'public/index.html')

if __name__ == "__main__":
    main()