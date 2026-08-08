import json
from pathlib import Path

# Change this to your Instagram export folder
INSTAGRAM_EXPORT = Path(
    "/Users/MAC/Downloads/instagram-wa5i7-2026-08-08-3m99ssse"
)

INPUT_FILE = Path("instagram_content.json")
OUTPUT_FILE = Path("instagram_content_with_media.json")


VIDEO_EXTENSIONS = {
    ".mp4",
    ".mov",
    ".m4v",
    ".avi",
    ".webm",
    ".mkv"
}

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif",
    ".heic"
}


def get_media_type(file):
    extension = file.suffix.lower()

    if extension in VIDEO_EXTENSIONS:
        return "video"

    if extension in IMAGE_EXTENSIONS:
        return "image"

    return None


def find_media_files():
    media_files = []

    print("Scanning Instagram export...")

    for file in INSTAGRAM_EXPORT.rglob("*"):

        if not file.is_file():
            continue

        media_type = get_media_type(file)

        if media_type:
            media_files.append({
                "path": str(file),
                "name": file.name,
                "type": media_type
            })

    return media_files


def main():

    # Load JSON
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        content = json.load(f)

    # Find all media
    media_files = find_media_files()

    print(f"Found {len(media_files)} media files")

    videos = [
        x for x in media_files
        if x["type"] == "video"
    ]

    images = [
        x for x in media_files
        if x["type"] == "image"
    ]

    print(f"Videos: {len(videos)}")
    print(f"Images: {len(images)}")

    # Add media information to JSON
    for item in content:

        item["media_type"] = "unknown"
        item["media_file"] = None

    # Save result
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            content,
            f,
            indent=2,
            ensure_ascii=False
        )

    print()
    print("Done!")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()