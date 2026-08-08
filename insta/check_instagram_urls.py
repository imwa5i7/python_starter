import json
from collections import Counter

with open("instagram_messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

urls = []

for message in messages:
    for link in message.get("links", []):
        url = link.get("url", "")
        if url:
            urls.append(url)

print("Messages:", len(messages))
print("Total URLs:", len(urls))
print()

categories = Counter()

for url in urls:
    if "instagram.com/reel/" in url:
        categories["/reel/"] += 1
    elif "instagram.com/reels/" in url:
        categories["/reels/"] += 1
    elif "instagram.com/p/" in url:
        categories["/p/"] += 1
    elif "instagram.com/" in url:
        categories["other Instagram"] += 1
    else:
        categories["non-Instagram"] += 1

print("URL types:")
for category, count in categories.items():
    print(f"{category}: {count}")