# Task 4: Failure Cases and Behavioral Analysis

## Executive Summary

To systematically evaluate the strengths and failure modes of keyword-based retrieval (**TF-IDF**) versus dense semantic vector retrieval (**Sentence-Transformers `all-MiniLM-L6-v2`**), both systems were benchmarked against a curated test suite of 12 queries on a 30-document corpus derived from the SciFact biomedical dataset.

### Benchmark Evaluation Summary:
| Retrieval System | Model Architecture | Hit Rate@3 (%) | MRR@3 |
|:---|:---|:---:|:---:|
| **Keyword Search** | Sparse TF-IDF + Cosine Similarity | **91.67%** | **0.8750** |
| **Semantic Search** | Dense Bi-Encoder (`all-MiniLM-L6-v2`) | **100.00%** | **1.0000** |

While both systems demonstrated strong overall retrieval capabilities on exact keyword queries, a granular examination of individual queries reveals critical failure modes and behavioral discrepancies. Below is a detailed analysis of two prominent failure/unexpected cases, followed by a comparative case on domain nomenclature, complete with root cause diagnoses and architectural solutions.

---

## Failure Case 1: TF-IDF Complete Retrieval Failure on Ambiguous / Broad Query

### Case Profile
* **Query ID**: `q12`
* **Query Text**: `"stem cell development"`
* **Query Category**: Ambiguity / Broad Concept
* **Expected Document**: **Doc `92499`** — *"The journey of developing hematopoietic stem cells."*

### Quantitative Retrieval Results (Top-3):
| Metric / System | TF-IDF (Keyword Search) | Semantic Search (`all-MiniLM-L6-v2`) |
|:---|:---|:---|
| **Hit at Top 3** | **False (0.0)** | **True (1.0)** |
| **Rank 1** | Doc `104130` (Score: **0.144**) | Doc **`92499`** (Score: **0.583**) *(Expected)* |
| **Rank 2** | Doc `5836` (Score: **0.141**) | Doc `36474` (Score: **0.445**) |
| **Rank 3** | Doc `33370` (Score: **0.133**) | Doc `106301` (Score: **0.403**) |
| **Position of Expected Doc** | **Not in Top 3 (Score: 0.082)** | **Rank 1 (Score: 0.583)** |

---

### Root Cause Analysis: Why Did TF-IDF Fail?

1. **The Term-Frequency Saturation Trap**:
   * In Document `92499`, the biological process of stem cell ontogeny is discussed conceptually using morphological and descriptive terms: *"HSCs develop during embryogenesis"*, *"functional HSCs"*, *"undergo self-renewing divisions"*, *"embryonic niches"*, and *"maturation"*. The literal two-word phrase *"stem cell"* appears only a few times.
   * Conversely, competing documents in the corpus discuss specific specialized stem cell applications and happen to repeat the raw tokens *"stem"* and *"cells"* with much higher frequency:
     * Doc `104130` (*craniofacial bone mesenchymal stem cells*)
     * Doc `5836` (*myeloid-derived suppressor cells in malignancy*)
     * Doc `33370` (*glioblastoma cancer stem cells*)
   * Because TF-IDF scores documents as a weighted dot product of matching term frequencies, the documents that heavily repeated *"stem"* and *"cell"* accumulated higher scores than the document that actually focused on *developmental stem cell biology*.

2. **Inability to Model Contextual Semantics**:
   * TF-IDF treats terms independently (Bag-of-Words). It cannot recognize that *"development"* in the query aligns contextually with *"embryogenesis"*, *"journey"*, *"migratory niches"*, and *"specification from mesoderm"* in Document `92499`.
   * Semantic search succeeded decisively (score `0.583` vs `0.445` for rank 2) because the dense bi-encoder projected the query into a latent embedding space where developmental biology concepts are strongly clustered together.

### Proposed Solutions

1. **BM25 with N-Gram Indexing**:
   * Replace vanilla TF-IDF with BM25 (which applies non-linear term frequency saturation, preventing repetitive keyword spam from dominating).
   * Index word bigrams (`stem cell`) and character n-grams to reward proximity matches over disconnected single tokens.
2. **Hybrid Search via Reciprocal Rank Fusion (RRF)**:
   * Combine lexical sparse search (BM25) with dense vector search (Sentence-Transformers) using Reciprocal Rank Fusion:
     $$\text{RRF\_Score}(d) = \sum_{m \in \{\text{dense}, \text{sparse}\}} \frac{1}{k + \text{rank}_m(d)}$$
   * This ensures that whenever exact keyword counts are ambiguous or diluted, dense semantic affinity rescues the document into the top ranks.

---

## Failure Case 2: TF-IDF Spurious Lexical Match (Keyword Trap) on Paraphrased Query

### Case Profile
* **Query ID**: `q07`
* **Query Text**: `"reservoir of regenerative cells in skull joints for head skeleton repair"`
* **Query Category**: Paraphrase / Semantic Equivalency
* **Expected Document**: **Doc `104130`** — *"The suture provides a niche for mesenchymal stem cells of craniofacial bones"*

### Quantitative Retrieval Results (Top-3):
| Metric / System | TF-IDF (Keyword Search) | Semantic Search (`all-MiniLM-L6-v2`) |
|:---|:---|:---|
| **Hit at Top 3** | **True (Sub-optimal Rank 2)** | **True (Rank 1)** |
| **Rank 1** | **Doc `97884` (Score: 0.172)** *(Incorrect)* | **Doc `104130` (Score: 0.450)** *(Expected)* |
| **Rank 2** | Doc **`104130`** (Score: **0.144**) *(Expected)* | Doc `92499` (Score: **0.301**) |
| **Rank 3** | Doc `143251` (Score: **0.107**) | Doc `36474` (Score: **0.301**) |

---

### Root Cause Analysis: Why Did TF-IDF Produce Unexpected Results?

1. **Vocabulary Mismatch and the "Keyword Trap"**:
   * The query used natural, paraphrased terminology:
     * *"skull joints"* instead of the medical term *"cranial sutures"*.
     * *"reservoir"* instead of the scientific term *"niche"*.
     * *"regenerative cells"* instead of *"mesenchymal stem cells"*.
     * *"head skeleton repair"* instead of *"craniofacial bone injury repair"*.
   * In Document `104130`, the authors used the rigorous scientific terms (*"suture"*, *"niche"*, *"craniofacial"*). The only overlapping token between the query and target document was *"cells"* and *"repair"*.

2. **Polysemy and Lack of Compositional Understanding**:
   * Document `97884` is titled *"The sacroiliac joint in the spondyloarthropathies"* and discusses inflammatory spinal arthritis. It contains multiple mentions of the token *"joint"*.
   * Because the query included the word *"joints"*, TF-IDF matched the token *"joint"* to Document `97884`.
   * Because TF-IDF cannot compose words into higher-level phrases (it cannot discern that *"skull joints"* represents an entirely different anatomical concept from the *"sacroiliac joint"*), it ranked the completely irrelevant arthritis document at **Rank 1**.
   * Semantic search remained unfooled: it ranked Document `104130` at **Rank 1** (`0.450`), while the irrelevant joint paper `97884` did not even appear in the top 3.

### Proposed Solutions

1. **Domain-Specific Query Expansion (Thesaurus / Ontology Linking)**:
   * Implement automated query expansion using biomedical ontologies such as UMLS (Unified Medical Language System) or MeSH (Medical Subject Headings).
   * Mapping colloquial query terms (e.g., *"skull joint"* $\rightarrow$ *"cranial suture"*, *"head bones"* $\rightarrow$ *"craniofacial bones"*) bridges the vocabulary gap before computing sparse token overlaps.
2. **Two-Stage Re-ranking Pipeline (Cross-Encoder)**:
   * Implement a two-stage retrieval pipeline:
     * **Stage 1 (Candidate Generation)**: Retrieve top-20 candidates using fast sparse (TF-IDF/BM25) and dense bi-encoders.
     * **Stage 2 (Cross-Encoder Re-ranking)**: Feed query-document pairs into a Cross-Encoder (e.g., `cross-encoder/ms-marco-MiniLM-L-6-v2`). Cross-encoders perform full all-to-all cross-attention between every query token and document token, instantly recognizing that a spinal joint paper has zero contextual relevance to skull regenerative cells.

---

## Comparative Observation 3: Semantic Score Compression on Technical Alphanumeric Codes

### Case Profile
* **Query ID**: `q10`
* **Query Text**: `"MDSC expansion via S100A9 and CD33 pathway"`
* **Query Category**: Technical Terminology & Gene/Protein Nomenclature
* **Expected Document**: **Doc `5836`** — *"Induction of myelodysplasia by myeloid-derived suppressor cells."*

### Quantitative Retrieval Results:
| Retrieval System | Expected Doc Rank | Expected Doc Score | Rank 2 Score | Score Margin ($\Delta$) |
|:---|:---:|:---:|:---:|:---:|
| **TF-IDF (Keyword)** | **Rank 1** | **0.482** | 0.037 | **+0.445 (Huge Margin)** |
| **Semantic Search** | **Rank 1** | **0.349** | 0.286 | **+0.063 (Narrow Margin)** |

### Behavioral Insight:
* **Why TF-IDF Excelled**: Distinct alphanumeric tokens such as `"S100A9"` and `"CD33"` have extremely high Inverse Document Frequency (IDF) because they appear in only one document across the corpus. TF-IDF acts as an exact hash lookup, yielding an unambiguous score margin of `+0.445` above the runner-up.
* **Why Semantic Search Was Less Distinctive**: General-purpose Sentence-Transformers (`all-MiniLM-L6-v2`) use subword tokenization (WordPiece). Rare scientific identifiers like `"S100A9"` are split into fragments (`['s', '##100', '##a', '##9']`). Without specialized pretraining on biomedical corpora, the dense embedding dilutes this exact entity match, resulting in a modest confidence margin (`+0.063`) over irrelevant documents.
* **Solution**: For biomedical applications, use domain-pretrained encoders such as **SciBERT**, **BioLinkBERT**, or **PubMedBERT**, combined with exact keyword filtering.

---

## Summary Matrix of Retrieval Behaviors

| Scenario | TF-IDF (Keyword) Behavior | Semantic Search Behavior | Preferred Architecture |
|:---|:---|:---|:---|
| **Exact Title & Term Match** | Excellent (Fast, precise) | Excellent (High confidence) | Sparse or Dense |
| **Paraphrased / Synonym Query** | **Fails / Degrades** (Vocabulary mismatch) | **Robust** (Captures semantic intent) | **Dense Bi-Encoder** |
| **Ambiguous / High-Level Query** | **Fails** (Dominance of raw token count) | **Robust** (Contextual disambiguation) | **Dense Bi-Encoder** |
| **Rare Alphanumeric Codes / IDs** | **Superior** (IDF pinpoints unique tokens) | Moderate (Subword dilution) | **Sparse (BM25 / TF-IDF)** |

---

## Final Recommendation: Production Architecture

To eliminate the failure modes identified above, a robust production search system should deploy a **Hybrid Multi-Stage Search Pipeline**:

```
[ User Query ]
       │
       ├───► [ BM25 / Sparse Retrieval ] ──────────► Top 20 Candidates
       │                                                    │
       └───► [ Dense Bi-Encoder (MiniLM/SciBERT) ] ──► Top 20 Candidates
                                                            │
                                                [ Reciprocal Rank Fusion ]
                                                            │
                                                Top 15 Merged Candidates
                                                            │
                                                [ Cross-Encoder Re-ranker ]
                                                            │
                                                [ Final Ranked Top-K Results ]
```

1. **Candidate Retrieval**: Run BM25 and Dense Vector search in parallel to retrieve candidate subsets.
2. **Rank Fusion**: Merge the candidate sets via Reciprocal Rank Fusion (RRF) to protect against both vocabulary mismatch and subword dilution.
3. **Cross-Attention Re-ranking**: Score the merged top candidates with a Cross-Encoder to guarantee semantic precision and eliminate keyword traps before returning results to the end user.
