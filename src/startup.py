import os, shutil
public = 'public'
static = 'static'

def setup_public(source: str = static, destination: str = public) -> None:
    if not os.path.exists(source):
        raise Exception(f"source \"{source}\" does not exist")
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)
    source_contents: list[str] = os.listdir(source)
    for path in source_contents:
        full_path = os.path.join(source, path)
        if os.path.isfile(full_path):
            shutil.copy(full_path, destination)
        else:
            new_destination = os.path.join(destination, path)
            setup_public(full_path, new_destination)