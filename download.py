import pandas as pd
from huggingface_hub import list_repo_files, hf_hub_download

REPO = "akasheroor/American-Sign-Language-Dataset"
WORD = "hello"

files = list_repo_files(REPO, repo_type="dataset")
csv_name = [f for f in files if f.endswith(".csv")][0]
df = pd.read_csv(hf_hub_download(REPO, csv_name, repo_type="dataset"))

names = df[df["word"] == WORD]["videos"].head(3)

for name in names:
    matches = [f for f in files if f.split("/")[-1] == name]
    print(name, "->", matches)
    if matches:
        path = hf_hub_download(REPO, matches[0], repo_type="dataset",
                               local_dir=f"data/{WORD}")
        print("Saved:", path)