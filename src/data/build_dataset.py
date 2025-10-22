from pathlib import Path
import pandas as pd
from tqdm import tqdm

def build_speech_dataframe(base_path: str):
    """
    Walk through all session folders and build a dataframe:
    year | country | text
    """
    base = Path(base_path)
    data = []

    for session_dir in tqdm(sorted(base.glob("Session*"))):
        # extract year from folder name
        year = session_dir.name.split("-")[-1].strip()
        for file in session_dir.glob("*.txt"):
            if file.name.startswith("._"):
                continue
            country = file.stem.strip()
            try:
                text = file.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = file.read_text(errors="ignore")
            data.append({"year": int(year), "country": country, "text": text})

    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    project_root = Path(__file__).parents[2]
    speeches_path = project_root / "data" / "interim" / "UN General Debate Corpus" / "UNGDC_1946-2024" / "TXT"

    df = build_speech_dataframe(speeches_path)
    print(df.shape)
    print(df.head())

    # Save to processed folder
    processed_path = project_root / "data" / "processed"
    processed_path.mkdir(parents=True, exist_ok=True)
    df.to_parquet(processed_path / "un_speeches.parquet", index=False)
    print("✅ Saved dataframe to data/processed/un_speeches.parquet")

