from pathlib import Path
import requests

RAW_DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
BIOLINK_URL = "https://raw.githubusercontent.com/biolink/biolink-model/refs/heads/master/project/owl/biolink_model.owl.ttl"
BIOLINK_FILE = RAW_DATA_DIR / "biolink_model.owl.ttl"

RELATIONSONTOLOGY_URL = "https://raw.githubusercontent.com/oborel/obo-relations/master/ro.owl"
RELATIONSONTOLOGY_FILE = RAW_DATA_DIR / "ro.owl"

def download_file(url, dest):
    response = requests.get(url)
    if response.status_code == 200:
        with open(dest, 'wb') as f:
            f.write(response.content)
        print(f"Downloaded {url} to {dest}")
    else:
        print(f"Failed to download {url}. Status code: {response.status_code}")
        quit()

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
download_file(BIOLINK_URL, BIOLINK_FILE)
download_file(RELATIONSONTOLOGY_URL, RELATIONSONTOLOGY_FILE)

