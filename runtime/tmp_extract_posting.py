import json
import re

with open("C:/Users/lionelke/Downloads/JARVIS/runtime/tmp_schonfeld_dmfi.json") as f:
    d = json.load(f)

print(d.get("title"))
print(d.get("location"))
print(d.get("absolute_url"))
print(d.get("updated_at"))
print(d.get("first_published"))

content = d.get("content", "")
text = re.sub("<[^>]+>", chr(10), content)
text = text.replace("&amp;", "&").replace("&nbsp;", " ")
print(text)
