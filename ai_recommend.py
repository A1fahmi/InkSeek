import ast
import json
from google import genai
from recommend import df, recommend

client = genai.Client()
MODEL = "gemini-3.1-flash-lite"

all_tags = sorted({t for row in df["tags"] for t in ast.literal_eval(row)})

request = input("What do you want to read? ")

# AI call 1: turn the request into tags
prompt1 = f"""Pick 1 to 3 tags that match this request: {request}
Use only tags from this list: {all_tags}
Answer with a JSON list only."""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt1,
    config={"response_mime_type": "application/json"},
)
tags = json.loads(response.text)
print("Tags:", tags)

# pandas finds 10 candidates
picks = recommend(tags, n=10)

# AI call 2: choose 3 and explain
prompt2 = f"""The reader asked for: {request}
Choose the 3 best from this list only, using the descriptions.
For each, give the title and one short sentence on why it fits. No spoilers.

{picks[["title", "description"]].to_string(index=False, max_colwidth=None)}"""

answer = client.models.generate_content(model=MODEL, contents=prompt2)
print(answer.text)