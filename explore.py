import pandas as pd
from huggingface_hub import list_repo_files, hf_hub_download

REPO = "akasheroor/American-Sign-Language-Dataset"

# 1. See what files exist
files = list_repo_files(REPO, repo_type="dataset")
others = [f for f in files if not f.endswith(".mp4")]
print("Total files:", len(files))
print("Non-video files:", others)

# 2. Download only the CSV (the index of word -> video)
csv_name = [f for f in others if f.endswith(".csv")][0]
df = pd.read_csv(hf_hub_download(REPO, csv_name, repo_type="dataset"))

# 3. Look at it
print(df.head())
print("Videos:", len(df))
print("Words:", df["word"].nunique())
print(df[df["word"].str.upper() == "HELLO"].head())