import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from keyword_search import TFIDFSearch
from semantic_search import SemanticSearch


class HybridSearch:
  """Hybrid Search Engine combining TF-IDF (keyword) and Dense Embeddings (semantic) retrieval
   
          combination: score = alpha * semantic_score + (1 - alpha) * tfidf_score.
   """

  def __init__(
      self,
      tfidf_engine: TFIDFSearch = None,
      semantic_engine: SemanticSearch = None,
      alpha: float = 0.5,
  ):
   
    self.tfidf = tfidf_engine if tfidf_engine is not None else TFIDFSearch()
    self.semantic = (
        semantic_engine if semantic_engine is not None else SemanticSearch()
    )
    self.alpha = alpha

    self.documents = self.tfidf.documents
    self.doc_ids = self.tfidf.doc_ids

  def search(self, query: str, top_k: int = 3):
    query_tfidf = self.tfidf.vectorizer.transform([query])
    tfidf_scores = cosine_similarity(
        query_tfidf, self.tfidf.tfidf_matrix
    ).flatten()

    query_embedding = self.semantic.encoder.encode(
        [query], convert_to_numpy=True, show_progress_bar=False
    )
    semantic_scores = cosine_similarity(
        query_embedding, self.semantic.doc_embeddings
    ).flatten()

    fused_scores = (self.alpha * semantic_scores) + (
        (1.0 - self.alpha) * tfidf_scores
    )

    top_indices = np.argsort(fused_scores)[::-1][:top_k]

    results = []
    for idx in top_indices:
      results.append({
          "doc_id": self.doc_ids[idx],
          "title": self.documents[idx].get("title", ""),
          "text": self.documents[idx].get("text", ""),
          "Fused score": float(fused_scores[idx]),
          "tfidf_score": float(tfidf_scores[idx]),
          "semantic_score": float(semantic_scores[idx]),
      })

    return results


if __name__ == "__main__":
  hybrid_engine = HybridSearch(alpha=0.5)
  sample_query = "stem cell development"
  print(f"\nTesting Hybrid Query: '{sample_query}'")

  results = hybrid_engine.search(sample_query, top_k=3)
  for rank, res in enumerate(results, start=1):
    print(
        f"\nRank {rank} | Doc ID: {res['doc_id']} | Hybrid Score:"
        f" {res['Fused score']:.4f} (TF-IDF: {res['tfidf_score']:.4f}, Semantic:"
        f" {res['semantic_score']:.4f})"
    )
    print(f"Title: {res['title']}")
