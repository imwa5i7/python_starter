import json
from pathlib import Path

INPUT_FILE = Path("instagram_messages.json")
OUTPUT_FILE = Path("instagram_reels.json")


def is_instagram_reel(url):
    return (
        "instagram.com/reel/" in url
        or "instagram.com/reels/" in url
    )


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        messages = json.load(f)

    reels = []
    seen_urls = set()

    for message in messages:
        for link in message.get("links", []):
            url = link.get("url", "")

            if not is_instagram_reel(url):
                continue

            # Remove duplicate reels
            if url in seen_urls:
                continue

            seen_urls.add(url)

            reels.append({
                "url": url,
                "text": message.get("text"),
                "timestamp": message.get("timestamp"),
            })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(reels, f, indent=2, ensure_ascii=False)

    print(f"Total records: {len(messages)}")
    print(f"Unique reels:  {len(reels)}")
    print(f"Saved to:      {OUTPUT_FILE}")


if __name__ == "__main__":
    main()