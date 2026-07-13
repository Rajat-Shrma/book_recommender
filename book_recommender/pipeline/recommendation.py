import pickle
import numpy as np

from book_recommender.config.configuration import AppConfiguration


class Recommendation:

    def __init__(self):

        config = AppConfiguration().get_recommendation_config()

        self.model = pickle.load(open(config.trained_model_path, "rb"))
        self.book_pivot = pickle.load(open(config.book_pivot_serialized_objects, "rb"))
        self.final_rating = pickle.load(open(config.final_rating_serialized_objects, "rb"))

    def recommend(self, book_name):

        print("Input:", repr(book_name))

        book_name = book_name.strip()

        matches = self.book_pivot.index[
            self.book_pivot.index.str.lower() == book_name.lower()
        ]

        print("Matches:", matches.tolist())

        if len(matches) == 0:
            print("No match found")
            return []

        selected_book = matches[0]
        print("Selected:", selected_book)

        ids = np.where(self.book_pivot.index == selected_book)[0][0]

        distance, suggestion = self.model.kneighbors(
            self.book_pivot.iloc[ids, :].values.reshape(1, -1),
            n_neighbors=6
        )

        print("Suggestion:", suggestion)

        recommendations = []

        for book_id in suggestion[0][1:]:

            print("Book id:", book_id)

            title = self.book_pivot.index[book_id]

            row = self.final_rating[
                self.final_rating["title"] == title
            ].drop_duplicates("title")

            recommendations.append({
                "title": row.iloc[0]["title"],
                "author": row.iloc[0]["author"],
                "image": row.iloc[0]["image_url"]
            })

        print(recommendations)

        return recommendations