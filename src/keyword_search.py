import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TFIDFSearch:

  def __init__(self, corpus_file="data/processed/corpus_30.json"):
    self.corpus_file = corpus_file
    self.documents = []
    self.doc_ids = []
    self.vectorizer = TfidfVectorizer(stop_words="english")
    self.tfidf_matrix = None
    self._load_and_index()

  def _load_and_index(self):
    """Loads the processed corpus and builds the TF-IDF index matrix."""
    with open(self.corpus_file, "r", encoding="utf-8") as f:
      self.documents = json.load(f)

    corpus_texts = [
        f"{doc.get('title', '')} {doc.get('text', '')}".strip()
        for doc in self.documents
    ]
    self.doc_ids = [doc["doc_id"] for doc in self.documents]

    self.tfidf_matrix = self.vectorizer.fit_transform(corpus_texts)
    #                                   fit--calculates the IDF of the vocabulary
    #                                   transform--generates a tfidf vector for each document
    print(
        f"Indexed {len(self.documents)} documents with"
        f" {self.tfidf_matrix.shape[1]} vocabulary features."
    )

  def search(self, query: str, top_k: int = 3):
 
    query_vector = self.vectorizer.transform([query])

    scores = cosine_similarity(query_vector, self.tfidf_matrix).flatten()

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
  search_engine = TFIDFSearch()

  sample_query = "scientific research paper verification"
  print(f"\nTesting Query: '{sample_query}'")

  results = search_engine.search(sample_query, top_k=3)
  for rank, res in enumerate(results, start=1):
    print(
        f"\nRank {rank} | Doc ID: {res['doc_id']} | Score: {res['score']:.4f}"
    )
    print(f"Title: {res['title']}")
    print(f"Snippet: {res['text'][:150]}...")
