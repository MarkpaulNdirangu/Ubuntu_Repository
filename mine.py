import requests
import os
from urllib.parse import urlparse

def create_directory():
    os.makedirs("Fetched_Images", exist_ok=True)

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    elif not filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
        filename += ".jpg"
    return filename

def download_image(url):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    
        print(f"Image successfully downloaded and saved as {filepath}")
        return True
        
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Failed to connect to the server. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
    except IOError as io_err:
        print(f"Error saving the file: {io_err}")
    return False

def main():
    create_directory()
    url = input("Please enter the URL of the image to download: ")
    
    if not url:
        print("Error: No URL provided.")
        return
        
    if download_image(url):
        print("Download completed successfully!")
    else:
        print("Download failed. Please check the URL and try again.")

if __name__ == "__main__":
    main()
