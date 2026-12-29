"""Read and search the sanitised runbook in ../runbooks."""
import sys
from pathlib import Path
RUNBOOK_DIR = Path(__file__).resolve().parent.parent / "runbooks"

def load_runbooks():
    """Return a list of (filename, title, full text)for every runbook."""
    runbooks = []
    for path in sorted(RUNBOOK_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = path.stem
        for line in text.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        runbooks.append((path.name, title, text))
    return runbooks

def search(runbooks, keyword):
    """Return runbooks whose text contain the keyword (any case)."""
    keyword = keyword.lower()
    return [rb for rb in runbooks if keyword in rb[2].lower()]

def main():
    runbooks = load_runbooks()
    if len(sys.argv) < 2:
        print (f"Loaded {len(runbooks)} runbooks: ")
        for filename, title, _ in runbooks:
            print(f" {filename} - {title}")
        print ("\nTry a Search: pythonsrc/runbook_reader.py tape")
        return
    keyword = sys.argv[1]
    matches = search(runbooks, keyword)
    print (f"{len(matches)} runbook(s) mention '{keyword}':")
    for filename, title, _ in matches:
        print(f" {filename} - {title}")

if __name__ == "__main__":
    main()


