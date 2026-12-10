"""Download the four raw files (reviews + metadata for Appliances and All_Beauty) from Hugging Face.
Files go to data/raw/ (ignored by Git). Safe to re-run: finished files are skipped."""
from pathlib import Path
from huggingface_hub import hf_hub_download

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
REPO = "McAuley-Lab/Amazon-Reviews-2023"
FILES = [
    "raw/review_categories/Appliances.jsonl",
    "raw/meta_categories/meta_Appliances.jsonl",
    "raw/review_categories/All_Beauty.jsonl",
    "raw/meta_categories/meta_All_Beauty.jsonl",
]
for f in FILES:
    path = hf_hub_download(REPO, f, repo_type="dataset", local_dir=RAW)
    print("done", f, round(Path(path).stat().st_size / 1e6), "MB", flush=True)
