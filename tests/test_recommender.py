import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from recommender import MovieRecommender


class RecommenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recommender = MovieRecommender.from_csv(ROOT / "movies.csv")

    def test_catalogue_loads(self):
        self.assertGreaterEqual(len(self.recommender.titles()), 15)

    def test_recommendations_exclude_selected_movie(self):
        result = self.recommender.recommend("Inception", limit=5)
        self.assertEqual(len(result), 5)
        self.assertNotIn("Inception", result["title"].tolist())

    def test_recommendations_are_ranked(self):
        result = self.recommender.recommend("Inception", limit=5)
        scores = result["similarity"].tolist()
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_unknown_title_raises(self):
        with self.assertRaises(ValueError):
            self.recommender.recommend("Not A Movie")

    def test_genre_preferences_are_prioritized(self):
        result = self.recommender.recommend("Inception", limit=5, preferred_genres=["Animation"])
        self.assertIn("Animation", result.iloc[0]["genres"])


if __name__ == "__main__":
    unittest.main()
