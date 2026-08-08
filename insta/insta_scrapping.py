from bs4 import BeautifulSoup
from pathlib import Path
import json
import re
import sys


def scrape_instagram_messages(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    print(f"Reading: {path}")

    html = path.read_text(encoding="utf-8")

    soup = BeautifulSoup(html, "lxml")

    messages = []

    # Instagram export HTML generally contains message blocks.
    # We inspect elements containing message-like content.
    for element in soup.find_all(["div", "li"]):

        text = element.get_text(" ", strip=True)

        if not text:
            continue

        # Look for timestamp-like text
        timestamp = None

        time_element = element.find("time")

        if time_element:
            timestamp = (
                time_element.get("datetime")
                or time_element.get_text(" ", strip=True)
            )

        # Extract links
        links = []

        for a in element.find_all("a", href=True):
            links.append({
                "text": a.get_text(" ", strip=True),
                "url": a["href"]
            })

        # Extract images/videos
        media = []

        for img in element.find_all("img", src=True):
            media.append({
                "type": "image",
                "src": img["src"],
                "alt": img.get("alt")
            })

        for video in element.find_all("video"):
            if video.get("src"):
                media.append({
                    "type": "video",
                    "src": video["src"]
                })

        # Only keep elements that look like actual messages
        if timestamp or links or media:
            messages.append({
                "text": text,
                "timestamp": timestamp,
                "links": links,
                "media": media
            })

    return messages


def save_json(data, output_file):
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(data)} records to {output_file}")


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage:")
        print("python scrape_instagram.py /path/to/message_1.html")
        sys.exit(1)

    input_file = sys.argv[1]

    messages = scrape_instagram_messages(input_file)

    save_json(messages, "instagram_messages.json")