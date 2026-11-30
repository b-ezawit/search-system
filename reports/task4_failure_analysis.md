# Task 4: Failure Cases Analysis

### Case 1: TF-IDF Failure on Ambiguous Query (`q12`)

* **Query, Expected Document, and Actual Results**:
  * **Query**: `"stem cell development"`
  * **Expected Document**: Doc `92499` (*"The journey of developing hematopoietic stem cells."*)
  * **Actual Results**: TF-IDF completely missed Doc `92499` in the top 3 (retrieved docs `104130`, `5836`, and `33370`). In contrast, Semantic Search retrieved Doc `92499` at Rank 1.

* **Why the System Failed**:
  * Doc `92499` discusses stem cell development conceptually using words like *"embryogenesis"*, *"niches"*, and *"maturation"* rather than repeating the exact phrase *"stem cell"*. Unrelated documents repeated the words *"stem"* and *"cell"* more frequently, so TF-IDF scored them higher based solely on word count.

* **Possible Solution**:
  * Use **Semantic Search** or **Hybrid Retrieval** (combining TF-IDF with dense embeddings) to find documents based on overall conceptual meaning rather than raw keyword frequency.

---

### Case 2: TF-IDF Keyword Trap on Paraphrased Query (`q07`)

* **Query, Expected Document, and Actual Results**:
  * **Query**: `"reservoir of regenerative cells in skull joints for head skeleton repair"`
  * **Expected Document**: Doc `104130` (*"The suture provides a niche for mesenchymal stem cells of craniofacial bones"*)
  * **Actual Results**: TF-IDF incorrectly ranked an unrelated arthritis paper (Doc `97884`: *"The sacroiliac joint in the spondyloarthropathies"*) at Rank 1, pushing target Doc `104130` to Rank 2. Semantic Search correctly retrieved Doc `104130` at Rank 1.

* **Why the System Failed**:
  * Vocabulary mismatch. The query used the everyday synonym *"skull joints"* instead of the medical term *"cranial sutures"*. TF-IDF matched the token *"joints"* to a paper about spinal joint arthritis, lacking the semantic understanding to see it had nothing to do with skull bone repair.

* **Possible Solution**:
  * Use **Semantic Search** or **Query Expansion** (using a medical thesaurus to automatically map synonyms like *"skull joints"* $\rightarrow$ *"cranial sutures"*).
