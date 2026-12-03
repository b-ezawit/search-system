# Semantic Search and Information Retrieval System


A comparative study and implementation of **Keyword-based Search (TF-IDF)**, **Dense Semantic Search (Sentence-Transformers)**, and **Hybrid Search** on scientific literature from the BEIR SciFact dataset.

---

## 📌 Project Overview

This project builds, benchmarks, and analyzes three distinct information retrieval approaches:
1. **Keyword Search (TF-IDF)**: Classical sparse lexical retrieval using term frequency-inverse document frequency and cosine similarity.
2. **Semantic Search (Dense Embeddings)**: Neural retrieval using a pretrained Sentence-Transformer (`all-MiniLM-L6-v2`) to capture contextual meaning beyond exact wording.
3. **Hybrid Search (Fusion)**: A unified system combining sparse keyword scores and dense vector scores to eliminate vocabulary mismatches while preserving exact technical precision.

---

## 📂 Project Structure

```text
semantic-search-system/
│
├── data/
│   ├── raw/                              # Raw SciFact dataset files
│   └── processed/
│       ├── corpus_30.json                # Sample of 30 scientific documents
│       └── test_queries.json             # 12 test queries with pre-evaluation ground truth
│
├── src/
│   ├── data_loader.py                    # Downloads SciFact and extracts corpus (Task 1)
│   ├── keyword_search.py                 # TF-IDF retrieval implementation (Task 1)
│   ├── semantic_search.py                # Dense vector retrieval implementation (Task 2)
│   ├── hybrid_search.py                  # Hybrid search combining TF-IDF & dense embeddings (Task 5)
│   └── evaluation.py                     # Evaluates Hit Rate@3 and MRR@3 across all models (Task 3 & 5)
│
├── reports/
│   ├── documents_and_queries.md          # Reference tables for corpus documents and test queries
│   ├── task4_failure_analysis.md         # Detailed failure case analysis and behavioral study (Task 4)
│   └── task5_Investigate_an_Improvement.md # Hybrid search investigation, comparisons, and trade-offs (Task 5)
│
├── documents_and_queries.docx            # Formatted Word export of corpus and query tables
├── requirements.txt                      # Project dependencies
└── README.md                             # Project documentation
```

---

## ⚙️ Setup and Installation

### 1. Clone & Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

### Step 1: Download & Sample Corpus (Task 1)
```bash
python src/data_loader.py
```
*Downloads the SciFact dataset into `data/raw/` and extracts 30 documents into `data/processed/corpus_30.json`.*

### Step 2: Test Keyword Search (Task 1)
```bash
python src/keyword_search.py
```
*Builds the TF-IDF index and runs a test search.*

### Step 3: Test Semantic Search (Task 2)
```bash
python src/semantic_search.py
```
*Encodes the corpus using `all-MiniLM-L6-v2` and runs a semantic test query.*

### Step 4: Test Hybrid Search (Task 5)
```bash
python src/hybrid_search.py
```
*Runs the combined sparse + dense search engine.*

### Step 5: Run Full Benchmark Evaluation (Task 3 & 5)
```bash
python src/evaluation.py
```
*Runs all 12 test queries through TF-IDF, Semantic, and Hybrid search engines and prints the comparative benchmark table.*

---

## 📊 Benchmark Results

Evaluated across **12 test queries** covering Exact Keyword Matches, Paraphrased Queries, and Technical/Ambiguous Queries:

| Retrieval Approach | Hit Rate@3 (%) | MRR@3 | Key Strength | Main Limitation |
|:---|:---:|:---:|:---|:---|
| **TF-IDF (Keyword)** | **91.67%** | **0.8750** | Fast; precise on exact technical terms and gene codes | Fails on synonyms, paraphrasing, and broad queries |
| **Semantic Search** | **100.00%** | **1.0000** | Understands intent and meaning without keyword overlap | Slightly compressed confidence on rare alphanumeric codes |
| **Hybrid Search (Alpha=0.5)** | **100.00%** | **1.0000** | Best of both: robust to paraphrasing + exact code accuracy | Higher query latency (runs both models) |

---

## 📝 Key Findings Summary

* **Task 3 (Benchmark Design)**: Formulated 12 pre-annotated test queries across three distinct difficulty categories (exact matches, paraphrases, and technical/ambiguous concepts) with ground-truth document IDs established before evaluation.
* **Task 4 (Failure Analysis)**:
  * TF-IDF completely failed on `"stem cell development"` (`q12`) because competing irrelevant documents had higher raw word counts for *"stem"* and *"cell"*.
  * TF-IDF was fooled by `"skull joints"` (`q07`) into returning an unrelated spinal arthritis paper due to unigram matching on *"joints"*.
* **Task 5 (System Improvement)**: Hybrid Search successfully rescued TF-IDF's failures while maintaining high confidence on exact alphanumeric symbols, delivering an optimal, balanced retrieval system.
