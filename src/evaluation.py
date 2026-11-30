import json
from keyword_search import TFIDFSearch
from semantic_search import SemanticSearch
from hybrid_search import HybridSearch


def _extract_relevant_ids(item: dict) -> set[str]:
  """Extracts ground-truth relevant document IDs regardless of schema key name."""
  for key in (
      "relevant_doc_id",
      "doc_id",
      "target_doc_id",
      "relevant_id",
      "gold_doc_id",
  ):
    if key in item and item[key] is not None:
      val = item[key]
      if isinstance(val, list):
        return {str(v) for v in val}
      return {str(val)}

  for key in ("relevant_doc_ids", "relevant_ids", "doc_ids", "qrels"):
    if key in item and item[key] is not None:
      val = item[key]
      if isinstance(val, dict):
        return {str(k) for k, score in val.items() if score > 0}
      if isinstance(val, list):
        return {str(v) for v in val}
      return {str(val)}

  raise KeyError(
      "Could not find a relevant document ID field in test query item. "
      f"Available keys: {list(item.keys())}"
  )


def evaluate_search_engine(
    search_engine, test_queries_file="data/processed/test_queries.json"
):
  with open(test_queries_file, "r", encoding="utf-8") as f:
    test_data = json.load(f)

  hit_count = 0
  reciprocal_ranks = []
  total_queries = len(test_data)

  print(f"Evaluating {total_queries} queries...")

  for item in test_data:
    query = item["query"]
    relevant_doc_ids = _extract_relevant_ids(item)

    # Retrieve top 3 results
    results = search_engine.search(query, top_k=3)
    retrieved_doc_ids = [str(res["doc_id"]) for res in results]

    # 1. Evaluate Hit Rate@3
    if any(doc_id in relevant_doc_ids for doc_id in retrieved_doc_ids):
      hit_count += 1

    # 2. Evaluate MRR@3
    rr = 0.0
    for rank, doc_id in enumerate(retrieved_doc_ids, start=1):
      if doc_id in relevant_doc_ids:
        rr = 1.0 / rank
        break
    reciprocal_ranks.append(rr)

  hit_rate_at_3 = (hit_count / total_queries) * 100.0
  mrr_at_3 = sum(reciprocal_ranks) / total_queries

  return hit_rate_at_3, mrr_at_3


if __name__ == "__main__":
  print("Initializing search engines...")
  tfidf_engine = TFIDFSearch()
  semantic_engine = SemanticSearch()
  hybrid_engine = HybridSearch(
      tfidf_engine=tfidf_engine, semantic_engine=semantic_engine, alpha=0.5
  )

  print("\n--- Evaluating TF-IDF (Keyword) Search ---")
  tfidf_hit, tfidf_mrr = evaluate_search_engine(tfidf_engine)

  print("\n--- Evaluating Semantic Search ---")
  sem_hit, sem_mrr = evaluate_search_engine(semantic_engine)

  print("\n--- Evaluating Hybrid Search (Alpha=0.5) ---")
  hybrid_hit, hybrid_mrr = evaluate_search_engine(hybrid_engine)

  print("\n" + "=" * 55)
  print(f"{'Retrieval Approach':<22} | {'Hit Rate@3 (%)':<15} | {'MRR@3':<10}")
  print("=" * 55)
  print(f"{'TF-IDF (Keyword)':<22} | {tfidf_hit:<15.2f} | {tfidf_mrr:<10.4f}")
  print(f"{'Semantic Search':<22} | {sem_hit:<15.2f} | {sem_mrr:<10.4f}")
  print(f"{'Hybrid Search':<22} | {hybrid_hit:<15.2f} | {hybrid_mrr:<10.4f}")
