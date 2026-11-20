"""Strip XML tags from fetched eCFR section files and print plain text."""
import re
import sys

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("—", "--").replace("’", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"[ " + chr(9) + r"]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    print("=" * 24 + " " + path)
    print(text.strip())
