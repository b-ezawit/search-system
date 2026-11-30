import os

os.environ["HF_HUB_DISABLE_XET"] = "1"

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SemanticSearch:

  def __init__(
      self,
      corpus_file="data/processed/corpus_30.json",
      model_name="all-MiniLM-L6-v2",
  ):
    self.corpus_file = corpus_file
    self.model_name = model_name
    self.documents = []
    self.doc_ids = []
    self.encoder = None
    self.doc_embeddings = None
    self._load_and_encode()

  def _load_and_encode(self):
    """Loads the processed corpus, loads the embedding model,

    and pre-computes embeddings for all documents.
    """
    with open(self.corpus_file, "r", encoding="utf-8") as f:
      self.documents = json.load(f)

    # Extract text (combining title and text for rich semantic context)
    corpus_texts = [
        f"{doc.get('title', '')} {doc.get('text', '')}".strip()
        for doc in self.documents
    ]
    self.doc_ids = [doc["doc_id"] for doc in self.documents]

    print(
        f"Loading pretrained SentenceTransformer model: '{self.model_name}'..."
    )
    self.encoder = SentenceTransformer(self.model_name)

    print(f"Generating embeddings for {len(self.documents)} documents...")
    # Step 1: Generate embeddings for the document collection
    self.doc_embeddings = self.encoder.encode(
        corpus_texts, convert_to_numpy=True, show_progress_bar=False
    )
    print(f"Embedding matrix shape: {self.doc_embeddings.shape}")

  def search(self, query: str, top_k: int = 3):
    """Searches the document corpus for a given query using semantic embeddings.

    Args:
        query (str): The search query text.
        top_k (int): Number of top results to return.

    Returns:
        list of dict: Top-k matching document results with similarity scores.
    """
    # Step 2: Generate embedding for the user query
    query_embedding = self.encoder.encode(
        [query], convert_to_numpy=True, show_progress_bar=False
    )

    # Step 3: Calculate similarity scores between query and documents
    scores = cosine_similarity(query_embedding, self.doc_embeddings).flatten()

    # Step 4: Rank and return the top-k documents with their scores
    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []
    for idx in top_indices:
      results.append({
          "doc_id": self.doc_ids[idx],
          "title": self.documents[idx].get("title", ""),
          "text": self.documents[idx].get("text", ""),
          "score": float(scores[idx]),
      })
    return results


if __name__ == "__main__":
  # Quick test run
  semantic_engine = SemanticSearch()

  sample_query = "scientific research paper verification"
  print(f"\nTesting Semantic Query: '{sample_query}'")

  results = semantic_engine.search(sample_query, top_k=3)
  for rank, res in enumerate(results, start=1):
    print(
        f"\nRank {rank} | Doc ID: {res['doc_id']} | Score: {res['score']:.4f}"
    )
    print(f"Title: {res['title']}")
    print(f"Snippet: {res['text'][:150]}...")
    