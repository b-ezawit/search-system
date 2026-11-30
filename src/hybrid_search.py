import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from keyword_search import TFIDFSearch
from semantic_search import SemanticSearch


class HybridSearch:
  """Hybrid Search Engine combining TF-IDF (keyword) and Dense Embeddings (semantic) retrieval."""

  def __init__(
      self,
      tfidf_engine: TFIDFSearch = None,
      semantic_engine: SemanticSearch = None,
      alpha: float = 0.5,
      method: str = "linear",
  ):
    """Args:

        tfidf_engine: Existing TFIDFSearch instance or None (will initialize if
        None). semantic_engine: Existing SemanticSearch instance or None (will
        initialize if None). alpha: Weight between 0.0 and 1.0 for linear
        combination: score = alpha * semantic_score + (1 - alpha) * tfidf_score.
        Higher alpha favors semantic; lower favors keyword. method: 'linear'
        (weighted score) or 'rrf' (reciprocal rank fusion).
    """
    self.tfidf = tfidf_engine if tfidf_engine is not None else TFIDFSearch()
    self.semantic = (
        semantic_engine if semantic_engine is not None else SemanticSearch()
    )
    self.alpha = alpha
    self.method = method

    # Ensure documents and IDs align
    self.documents = self.tfidf.documents
    self.doc_ids = self.tfidf.doc_ids

  def search(self, query: str, top_k: int = 3):
    """Searches using both TF-IDF and Semantic search and fuses the results.

    Args:
        query (str): The search query text.
        top_k (int): Number of top results to return.

    Returns:
        list of dict: Top-k matching document results with combined scores.
    """
    # 1. Compute TF-IDF similarity scores across all corpus documents
    query_tfidf = self.tfidf.vectorizer.transform([query])
    tfidf_scores = cosine_similarity(
        query_tfidf, self.tfidf.tfidf_matrix
    ).flatten()

    # 2. Compute Semantic similarity scores across all corpus documents
    query_embedding = self.semantic.encoder.encode(
        [query], convert_to_numpy=True, show_progress_bar=False
    )
    semantic_scores = cosine_similarity(
        query_embedding, self.semantic.doc_embeddings
    ).flatten()

    # 3. Fuse scores
    if self.method == "rrf":
      # Reciprocal Rank Fusion
      k_constant = 60
      tfidf_ranks = np.argsort(np.argsort(-tfidf_scores)) + 1
      semantic_ranks = np.argsort(np.argsort(-semantic_scores)) + 1
      fused_scores = (1.0 / (k_constant + tfidf_ranks)) + (
          1.0 / (k_constant + semantic_ranks)
      )
    else:
      # Linear Combination
      # Normalize scores to [0, 1] range if max > 0
      t_max = np.max(tfidf_scores)
      t_norm = tfidf_scores / t_max if t_max > 0 else tfidf_scores

      s_max = np.max(semantic_scores)
      s_norm = semantic_scores / s_max if s_max > 0 else semantic_scores

      fused_scores = (self.alpha * s_norm) + ((1.0 - self.alpha) * t_norm)

    # 4. Rank by fused score
    top_indices = np.argsort(fused_scores)[::-1][:top_k]

    results = []
    for idx in top_indices:
      results.append({
          "doc_id": self.doc_ids[idx],
          "title": self.documents[idx].get("title", ""),
          "text": self.documents[idx].get("text", ""),
          "score": float(fused_scores[idx]),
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
        f" {res['score']:.4f} (TF-IDF: {res['tfidf_score']:.4f}, Semantic:"
        f" {res['semantic_score']:.4f})"
    )
    print(f"Title: {res['title']}")
