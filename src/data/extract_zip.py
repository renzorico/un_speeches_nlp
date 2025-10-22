import tarfile
from pathlib import Path
import zipfile

def extract_zip(source_path: str, destination_path: str):
    """Extracts a .zip file from data/raw to data/interim."""
    source = Path(source_path)
    dest = Path(destination_path)
    dest.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(source, "r") as zip_ref:
        zip_ref.extractall(dest)
        print(f"✅ Extracted {len(zip_ref.namelist())} files to {dest}")

def extract_tar_gz(source_path: str, destination_path: str):
    """Extracts .tar.gz files to a given destination"""
    source = Path(source_path)
    dest = Path(destination_path)
    dest.mkdir(parents=True, exist_ok=True)

    with tarfile.open(source, "r:gz") as tar:
        tar.extractall(path=dest)
        print(f"Extracted {len(tar.getnames())} files to {dest}")





if __name__ == "__main__":
    project_root = Path(__file__).parents[2]
    raw_zip = project_root / "data" / "raw" / "dataverse_files.zip"
    interim_dir = project_root / "data" / "interim"

    tar_path = project_root / "data" / "interim" / "UN General Debate Corpus" / "UNGDC_1946-2024.tar.gz"
    dest_path = project_root / "data" / "interim" / "UN General Debate Corpus" / "UNGDC_1946-2024"

    extract_tar_gz(tar_path, dest_path)

    extract_zip(raw_zip, interim_dir)

