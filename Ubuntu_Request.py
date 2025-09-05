import requests
import os
from urllib.parse import urlparse

# Directory to save images
SAVE_DIR = "Fetched_Images"

def fetch_image(url):
    try:
        # Fetch the image with a timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Check Content-Type header (must be an image)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Check Content-Length (skip if file too large, e.g. >10MB)
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 10 * 1024 * 1024:
            print(f"✗ Skipped (file too large): {url}")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"

        # Prevent duplicate downloads
        filepath = os.path.join(SAVE_DIR, filename)
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base}_{counter}{ext}"
            filepath = os.path.join(SAVE_DIR, filename)
            counter += 1

        # Save the image
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if it doesn't exist
    os.makedirs(SAVE_DIR, exist_ok=True)

    # Get multiple URLs from user
    urls = input("Please enter image URLs (comma separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")
    print("A person is a person through other persons. – Ubuntu")

if __name__ == "__main__":
    main()
