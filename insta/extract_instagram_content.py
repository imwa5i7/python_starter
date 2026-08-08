import json
from pathlib import Path
from urllib.parse import urlparse

INPUT_FILE = Path("instagram_messages.json")
OUTPUT_FILE = Path("instagram_content.json")


def classify_url(url):
    parsed = urlparse(url)
    path = parsed.path.rstrip("/")

    if "/reel/" in path:
        return "reel"

    if "/p/" in path:
        return "post"

    return None


def normalize_url(url):
    """
    Remove query parameters/fragments so the same Instagram
    content with slightly different URLs is treated as one item.
    """
    parsed = urlparse(url)

    return f"{parsed.scheme}://{parsed.netloc}{parsed.path.rstrip('/')}/"


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        messages = json.load(f)

    content = []
    seen = set()

    for message in messages:

        for link in message.get("links", []):
            raw_url = link.get("url", "")

            content_type = classify_url(raw_url)

            if content_type is None:
                continue

            url = normalize_url(raw_url)

            # Remove duplicate content
            if url in seen:
                continue

            seen.add(url)

            content.append({
                "type": content_type,
                "url": url,
                "text": message.get("text"),
                "timestamp": message.get("timestamp")
            })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            content,
            f,
            indent=2,
            ensure_ascii=False
        )

    reels = sum(1 for item in content if item["type"] == "reel")
    posts = sum(1 for item in content if item["type"] == "post")

    print("Done!")
    print(f"Original messages: {len(messages)}")
    print(f"Unique content:    {len(content)}")
    print(f"Reels:             {reels}")
    print(f"Posts (/p/):       {posts}")
    print(f"Saved to:          {OUTPUT_FILE}")


if __name__ == "__main__":
    main()