# Task 5: Investigate an Improvement — Hybrid Search

## 1. Chosen Improvement: Hybrid Search
We chose **Hybrid Search** (combining TF-IDF keyword search and Sentence-Transformers semantic search).

* **How it works**: It takes the normalized similarity score from TF-IDF and the normalized score from Semantic Search, then calculates a combined score:
  $$\text{Score}_{\text{Hybrid}} = 0.5 \times \text{Score}_{\text{Semantic}} + 0.5 \times \text{Score}_{\text{TF-IDF}}$$
* **Why we picked it**: In Task 4, TF-IDF failed on synonyms/broad topics, while Semantic Search was less sharp on rare gene codes. Hybrid Search combines the exact matching power of TF-IDF with the meaning understanding of Semantic Search.

---

## 2. Why Not the Other Options?

* **Why not Model Comparison compared to Hybrid?**
  * Our semantic model (`all-MiniLM-L6-v2`) already reached 100% Hit Rate@3. Testing another model would show almost the exact same high score, without solving TF-IDF's failure modes.
* **Why not Document Chunking compared to Hybrid?**
  * Our 30 documents are already short single-paragraph abstracts (around 200 words). Splitting short texts into smaller pieces would cut off context and hurt performance rather than help.
* **Why not Reranking compared to Hybrid?**
  * A second-stage cross-encoder adds extra delay and download size, but since our semantic search already placed the right document at Rank 1, reranking wouldn't visibly change the top results.

---

## 3. Evaluation Results

Using the same 12 test queries and ground-truth labels:

| Retrieval Approach | Hit Rate@3 (%) | MRR@3 |
|:---|:---:|:---:|
| **TF-IDF (Keyword)** | 91.67% | 0.8750 |
| **Semantic Search** | 100.00% | 1.0000 |
| **Hybrid Search (Alpha=0.5)** | **100.00%** | **1.0000** |

### How It Fixed the Failures:
* **Query `q12` (`"stem cell development"`):** TF-IDF missed this completely (score 0.0). Hybrid Search placed the correct document (`92499`) at **Rank 1**.
* **Query `q07` (`"reservoir of regenerative cells in skull joints for head skeleton repair"`):** TF-IDF fell into a keyword trap and picked an arthritis paper. Hybrid Search placed the true document (`104130`) at **Rank 1**.
* **Query `q10` (`"MDSC expansion via S100A9 and CD33 pathway"`):** Hybrid Search kept the strong exact-match score of the gene symbols while keeping semantic context.

---

## 4. Observed Trade-offs
* **Benefit**: More reliable search. Handles both exact keywords and natural conversational queries.
* **Cost (Trade-off)**: Query time is slightly slower because the computer must run both TF-IDF and the neural network for every search.

---

## 5. Impact of the Implemented Method
* **Fixed All Keyword Failures**: Raised Hit Rate@3 from 91.67% up to 100.00%, successfully finding documents that TF-IDF missed.
* **Eliminated False Keyword Traps**: Stopped irrelevant documents from winning just because they repeated a common word (like "joints").
* **Strong Confidence on Rare Codes**: Preserved high confidence scores for exact technical symbols (like gene names `S100A9` and `CD33`).
* **Perfect Overall Accuracy**: Achieved a 1.0000 MRR score, delivering the target document at Rank 1 across all 12 test queries.
