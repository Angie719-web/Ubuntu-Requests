import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise error for bad responses (4xx, 5xx)

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # If no filename in URL, generate one
            filename = "downloaded_image.jpg"

        # Save path
        save_path = os.path.join(save_dir, filename)

        # Write image in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully fetched and saved at: {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Error fetching the image: {req_err}")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    print("🌍 Ubuntu-Inspired Image Fetcher")
    print('"I am because we are" – Let’s fetch and share images together.')
    fetch_image()
