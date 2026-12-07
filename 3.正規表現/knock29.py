import json
import os
import re
import urllib.parse
import urllib.request

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

match = re.search(r"^\{\{基礎情報.*?\n(.*?)\n\}\}$", text, re.MULTILINE | re.DOTALL)
template = match.group(1)
fields = re.findall(r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\Z)", template, re.MULTILINE | re.DOTALL)
info = {k.strip(): v.strip() for k, v in fields}

flag_file = info["国旗画像"]

endpoint = "https://en.wikipedia.org/w/api.php"
params = {
    "action": "query",
    "format": "json",
    "prop": "imageinfo",
    "iiprop": "url",
    "titles": f"File:{flag_file}",
}
url = f"{endpoint}?{urllib.parse.urlencode(params)}"

# Wikimedia API は User-Agent を指定
req = urllib.request.Request(url, headers={"User-Agent": "NLP100Knock"})

with urllib.request.urlopen(req) as res:
    data = json.loads(res.read().decode("utf-8"))

for page in data["query"]["pages"].values():
    print(page["imageinfo"][0]["url"])
