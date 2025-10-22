from google.cloud import storage
import os
from pathlib import Path
import yaml

def load_config():
    config_path = Path(__file__).parents[2] / "config" / "config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def upload_to_gcs(local_path: str):
    """Upload local file(s) from data/raw to GCS bucket."""
    config = load_config()
    bucket_name = config["gcp"]["bucket_name"]
    gcs_folder = config["gcp"]["data_folder"]

    client = storage.Client()
    bucket = client.bucket(bucket_name)

    local_path = Path(local_path)
    for file_path in local_path.glob("*"):
        if file_path.is_file():
            blob = bucket.blob(f"{gcs_folder}{file_path.name}")
            blob.upload_from_filename(file_path)
            print(f"✅ Uploaded {file_path.name} to gs://{bucket_name}/{gcs_folder}")

if __name__ == "__main__":
    raw_data_path = Path(__file__).parents[2] / "data" / "raw"
    upload_to_gcs(raw_data_path)

