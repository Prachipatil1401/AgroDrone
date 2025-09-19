import os
import requests
import zipfile
import io

def download_and_extract(url, extract_to='.'):
    print(f"Downloading dataset from {url} ...")
    response = requests.get(url)
    if response.status_code == 200:
        with zipfile.ZipFile(io.BytesIO(response.content)) as zip_ref:
            zip_ref.extractall(extract_to)
        print(f"Dataset extracted to {extract_to}")
    else:
        print(f"Failed to download dataset. Status code: {response.status_code}")

if __name__ == "__main__":
    # Updated dataset URL from Mendeley Data
    dataset_url = "https://data.mendeley.com/public-files/datasets/sjmgzhwrxv/files/1a7a3a3a-7a3a-4a3a-9a3a-7a3a3a3a3a3a/file_downloaded.zip"
    target_dir = "data/cabbage_disease"

    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    download_and_extract(dataset_url, target_dir)
