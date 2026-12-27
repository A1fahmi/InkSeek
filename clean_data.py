import pandas as pd

df = pd.read_csv("data.csv")

# 1. keep only manhwa
manhwa = df[df["tags"].str.contains("manhwa|korea", case=False, na=False)]

# 2. remove novels (also catches Light Novel)
manhwa = manhwa[~manhwa["title"].str.contains("Novel)", regex=False)]

# 3. remove rows with no real description
manhwa = manhwa.dropna(subset=["description"])
manhwa = manhwa[~manhwa["description"].str.contains("doesn't have a synopsis", regex=False)]

# 4. mark promos, then remove the label from titles
manhwa = manhwa.copy()
manhwa["promo"] = manhwa["title"].str.contains("(promo)", case=False, regex=False)
manhwa["title"] = manhwa["title"].str.replace(r"(?i)\s*\(promo\)", "", regex=True)

# 5. for duplicates, keep the non-promo one
before = len(manhwa)
manhwa = manhwa.sort_values("promo").drop_duplicates(subset="title").sort_index()
print("duplicates removed:", before - len(manhwa))
manhwa = manhwa.drop(columns="promo")

manhwa.to_csv("manhwa_clean.csv", index=False)

print(manhwa.shape)
print(manhwa["rating"].notna().sum())