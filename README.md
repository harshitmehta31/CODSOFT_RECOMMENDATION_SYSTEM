# Task 4 – Movie Recommendation System

**CineMatch** is a content-based movie recommendation app built with Python, TF-IDF, cosine similarity and Streamlit.

## Run in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](notebooks/Task4_Recommendation_System.ipynb)

Open the notebook in Google Colab and select **Runtime → Run all**.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## How it works

1. Combines each movie's genres, overview, keywords, cast and director into a text profile.
2. Uses TF-IDF to convert the profiles into numerical vectors.
3. Uses cosine similarity to find movies with similar content.
4. Lets users optionally prioritize preferred genres.

The included `movies.csv` makes the project self-contained. No API key is required.

## Project structure

```text
CODSOFT_RECOMMENDATION_SYSTEM/
├── app.py
├── recommender.py
├── movies.csv
├── requirements.txt
├── README.md
├── notebooks/
│   └── Task4_Recommendation_System.ipynb
└── tests/
    └── test_recommender.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Note

The displayed match percentage is a relative text-similarity score, not a prediction of personal ratings.
