import pandas as pd

df = pd.read_csv("manhwa_clean.csv")

found = df["title"].str.extractall(r"\(([^)]*)\)")
print(found[0].value_counts().to_string())