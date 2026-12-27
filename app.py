import ast
import json
import streamlit as st
from google import genai
from recommend import df, recommend

client = genai.Client()
MODEL = "gemini-3.1-flash-lite"
all_tags = sorted({t for row in df["tags"] for t in ast.literal_eval(row)})

st.title("Manhwa Recommender")
request = st.text_input("What do you want to read?")

if st.button("Recommend") and request:
    with st.spinner("Searching..."):
        prompt1 = f"""Pick 1 to 3 tags that match this request: {request}
Use only tags from this list: {all_tags}
Answer with a JSON list only."""
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt1,
            config={"response_mime_type": "application/json"},
        )
        tags = json.loads(response.text)
        picks = recommend(tags, n=30)

        prompt2 = f"""The reader asked for: {request}
Choose the 10 best from this list only, using the descriptions.
Answer with a JSON list of the titles only, copied exactly.

{picks[["title", "description"]].to_string(index=False, max_colwidth=None)}"""
        answer = client.models.generate_content(
            model=MODEL,
            contents=prompt2,
            config={"response_mime_type": "application/json"},
        )
        titles = json.loads(answer.text)

    st.caption("Tags: " + ", ".join(tags))
    for title in titles:
        row = picks[picks["title"] == title.strip()]
        if not row.empty:
            st.subheader(row["title"].iloc[0])
            st.write(row["description"].iloc[0])