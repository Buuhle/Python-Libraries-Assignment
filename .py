import requests
import os
from urllib.parse import urlparse

def fetch_image(url, saved_files):
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"
        if filename in saved_files:
            print(f"✗ Duplicate detected, skipping: {filename}")
            return
        saved_files.add(filename)
        
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    urls = input("Enter image URLs separated by commas: ").split(",")
    urls = [url.strip() for url in urls if url.strip()]
    
    saved_files = set()
    
    for url in urls:
        fetch_image(url, saved_files)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
