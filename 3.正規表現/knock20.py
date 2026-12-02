import json
import os

in_path = "jawiki-country.json"
out_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        if article["title"] == "イギリス":               
            text = article["text"]
            with open(out_path, "w", encoding="utf-8") as out:
                out.write(text)
            break