import sys

def validate():
    url = sys.stdin.read().strip()
    if "wikipedia.org/wiki/" in url or url.endswith("/") or url.split("/")[-1] == "":
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    validate()

