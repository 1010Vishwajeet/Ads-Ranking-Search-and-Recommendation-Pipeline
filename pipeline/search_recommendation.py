
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class SearchRecommendation:
    def __init__(self, item_embeddings: pd.DataFrame):
        self.item_embeddings = item_embeddings.set_index('item_id')
        self.embedding_matrix = self.item_embeddings.values

    def recommend(self, query_embedding: np.ndarray, top_k: int = 5) -> pd.DataFrame:
        similarities = cosine_similarity([query_embedding], self.embedding_matrix)[0]
        top_indices = similarities.argsort()[-top_k:][::-1]
        top_items = self.item_embeddings.iloc[top_indices]
        top_items['score'] = similarities[top_indices]
        return top_items.reset_index()

# Example usage:
# embeddings_df = pd.read_csv('item_embeddings.csv')
# rec_engine = SearchRecommendation(embeddings_df)
# user_query = np.random.rand(1, embeddings_df.shape[1] - 1)
# recommendations = rec_engine.recommend(user_query.flatten())
# print(recommendations)
