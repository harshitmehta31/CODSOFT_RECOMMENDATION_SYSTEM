"""Content-based movie recommender using TF-IDF and cosine similarity."""
from __future__ import annotations

from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


REQUIRED_COLUMNS = {"title", "genres", "overview", "keywords", "cast", "director"}


class MovieRecommender:
    def __init__(self, data: pd.DataFrame):
        missing = REQUIRED_COLUMNS - set(data.columns)
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
        self.movies = data.copy().fillna("")
        self.movies["title"] = self.movies["title"].astype(str)
        self.movies["profile"] = self.movies.apply(
            lambda row: " ".join([
                str(row["genres"]), str(row["overview"]),
                str(row["keywords"]), str(row["cast"]), str(row["director"])
            ]), axis=1
        )
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(self.movies["profile"])
        self.similarity = cosine_similarity(self.matrix)

    @classmethod
    def from_csv(cls, path: str | Path) -> "MovieRecommender":
        return cls(pd.read_csv(path))

    def titles(self) -> list[str]:
        return self.movies["title"].tolist()

    def recommend(self, title: str, limit: int = 5,
                  preferred_genres: list[str] | None = None) -> pd.DataFrame:
        matches = self.movies.index[self.movies["title"].str.casefold() == title.casefold()].tolist()
        if not matches:
            raise ValueError(f"Movie not found: {title}")
        if limit < 1:
            raise ValueError("limit must be at least 1")

        index = matches[0]
        scores = self.similarity[index]
        ranked = sorted(
            (i for i in range(len(self.movies)) if i != index),
            key=lambda i: scores[i], reverse=True
        )
        if preferred_genres:
            wanted = {genre.casefold() for genre in preferred_genres}
            preferred = [
                i for i in ranked
                if wanted.intersection(
                    {g.strip().casefold() for g in str(self.movies.iloc[i]["genres"]).split("|")}
                )
            ]
            ranked = preferred + [i for i in ranked if i not in set(preferred)]

        result = self.movies.iloc[ranked[:limit]].copy()
        result["similarity"] = [float(scores[i]) for i in ranked[:limit]]
        return result.drop(columns=["profile"], errors="ignore")
