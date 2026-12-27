# InkSeek

AI-powered manhwa recommender: type what you want to read and get 10 picks.

![App demo](demo .gif)

## How it works
1. Gemini turns your request into tags
2. pandas ranks manhwa by matching tags, then rating
3. Gemini picks 10 from the top 30, and the app shows their original descriptions

## Data
[Manga, Manhwa and Manhua Dataset](https://www.kaggle.com/datasets/victorsoeiro/manga-manhwa-and-manhua-dataset)
(not included). After cleaning: 5,814 manhwa.

## Run it
1. Download the dataset and save it as `data.csv`
2. `pip install pandas google-genai streamlit`
3. `export GEMINI_API_KEY="your-key"`
4. `python clean_data.py`
5. `streamlit run app.py`

## What I learned
- Requiring every tag often gave no results, so I ranked by number of matches
- Real data needs cleaning: novels, duplicates, missing descriptions
- AI rewrites can differ from the source, so I show the original text

## Limitations
- The data only goes up to 2022
- The AI's choice of titles may not always be the best