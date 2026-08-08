import json
import subprocess
from pathlib import Path

JSON_FILE = Path("instagram_reels_fixed.json")

DOWNLOAD_DIR = Path.home() / "Downloads" / "instagram_reels"
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)


def main():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    urls = []

    for item in data:
        url = item.get("url")

        if url and url not in urls:
            urls.append(url)

    print(f"Found {len(urls)} unique URLs")
    print(f"Downloading to: {DOWNLOAD_DIR}")
    print()

    for index, url in enumerate(urls, start=1):
        print(f"[{index}/{len(urls)}] {url}")

        command = [
            "yt-dlp",

            # Output filename
            "-o",
            str(DOWNLOAD_DIR / f"%(autonumber)03d_%(id)s.%(ext)s"),

            # Don't download the same video twice
            "--no-overwrites",

            url,
        ]

        subprocess.run(command)

    print()
    print("Finished!")


if __name__ == "__main__":
    main()