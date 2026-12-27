import pandas as pd

df = pd.read_csv("manhwa_clean.csv")

def recommend(wanted_tags, n=5):
    matches = 0
    for tag in wanted_tags:
        has_tag = df["tags"].str.contains(f"'{tag}'", case=False, regex=False)
        matches = matches + has_tag.astype(int)

    result = df.assign(matches=matches)
    result = result[result["matches"] > 0]
    result = result.sort_values(["matches", "rating"], ascending=False)
    return result[["title", "rating", "year", "matches", "description"]].head(n)