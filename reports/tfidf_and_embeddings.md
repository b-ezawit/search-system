# TF-IDF Matrix & SentenceTransformer Document Embeddings (30 Documents)

Generated directly from `src/keyword_search.py` (`TFIDFSearch`) and `src/semantic_search.py` (`SemanticSearch`) on `data/processed/corpus_30.json`.

---

## 1. TF-IDF Matrix (`TFIDFSearch.tfidf_matrix`)

- **Matrix Type:** `scipy.sparse._csr.csr_matrix` (2D Sparse Matrix)
- **Shape:** `(30, 1849)` (`30` documents × `1849` vocabulary features)
- **Non-Zero Entries:** `2743` out of `55470` total cells (`95.05%` sparse zeros)
- **Normalization:** L2-normalized per document row (`norm='l2'`, every document vector has L2 norm = `1.0`)

### Sample Vocabulary Columns (First 10 Features Alphabetically)
`['001', '005', '006', '01', '012', '016', '045', '09', '10', '11']`

### Per-Document TF-IDF Vector Breakdown (All 30 Documents)

| # | Doc ID | Title | Non-Zero Terms | L2 Norm | Top 6 Highest-Weighted TF-IDF Terms (Term: Weight) |
|:---:|:---:|:---|:---:|:---:|:---|
| 1 | `4983` | Microstructural development of human newborn cerebra... | 103 / 1849 | 1.0000 | `matter`: 0.3891, `diffusion`: 0.3891, `white`: 0.3891, `term`: 0.2775, `infants`: 0.2334, `cerebral`: 0.1945 |
| 2 | `5836` | Induction of myelodysplasia by myeloid-derived suppr... | 119 / 1849 | 1.0000 | `mdsc`: 0.3962, `cd33`: 0.2641, `s100a9`: 0.1981, `myeloid`: 0.1981, `hematopoiesis`: 0.1981, `marrow`: 0.1981 |
| 3 | `7912` | BC1 RNA, the transcript from a master gene for ID el... | 65 / 1849 | 1.0000 | `bc1`: 0.3280, `id`: 0.3280, `rna`: 0.3096, `transcription`: 0.2924, `transcript`: 0.2733, `gene`: 0.2615 |
| 4 | `18670` | The DNA Methylome of Human Peripheral Blood Mononucl... | 120 / 1849 | 1.0000 | `methylome`: 0.3153, `pbmc`: 0.2522, `human`: 0.2262, `methylation`: 0.2249, `coding`: 0.1892, `cpg`: 0.1892 |
| 5 | `19238` | The human myelin basic protein gene is included with... | 91 / 1849 | 1.0000 | `mbp`: 0.6354, `golli`: 0.3631, `gene`: 0.2442, `transcription`: 0.2428, `exons`: 0.2269, `unit`: 0.1815 |
| 6 | `33370` | Targeting A20 Decreases Glioma Stem Cell Survival an... | 129 / 1849 | 1.0000 | `a20`: 0.6153, `gscs`: 0.3692, `glioma`: 0.3282, `survival`: 0.2560, `tumor`: 0.1829, `decreased`: 0.1671 |
| 7 | `36474` | Efficient targeting of expressed and silent genes in... | 71 / 1849 | 1.0000 | `hescs`: 0.3391, `targeting`: 0.2763, `pluripotent`: 0.2544, `generate`: 0.2268, `genes`: 0.2135, `efficient`: 0.1921 |
| 8 | `54440` | Empirical Bayesian models for analysing molecular se... | 106 / 1849 | 1.0000 | `serotypes`: 0.5540, `model`: 0.2440, `microarray`: 0.2308, `samples`: 0.2308, `combination`: 0.2308, `abundance`: 0.2058 |
| 9 | `70115` | Bayesian measures of model complexity and fit | 82 / 1849 | 1.0000 | `deviance`: 0.4280, `posterior`: 0.3180, `information`: 0.2544, `pd`: 0.2140, `parameters`: 0.2140, `bayesian`: 0.1908 |
| 10 | `70490` | Simplifying likelihood ratios | 32 / 1849 | 1.0000 | `ratios`: 0.4036, `likelihood`: 0.4036, `odds`: 0.2690, `interpreting`: 0.2690, `diagnostic`: 0.2192, `method`: 0.2031 |
| 11 | `72159` | induction of early IFN-inducible genes in the absenc... | 89 / 1849 | 1.0000 | `tlr7`: 0.4350, `ifn`: 0.4350, `pdcs`: 0.3729, `type`: 0.1877, `ligands`: 0.1864, `inducible`: 0.1662 |
| 12 | `79447` | Arteriolar function in visceral adipose tissue is im... | 129 / 1849 | 1.0000 | `visceral`: 0.4449, `adipose`: 0.3400, `tissue`: 0.1920, `depot`: 0.1907, `subcutaneous`: 0.1907, `fat`: 0.1907 |
| 13 | `87758` | Common Carotid Intima Media Thickness and Ankle-Brac... | 118 / 1849 | 1.0000 | `atheroma`: 0.4057, `correlation`: 0.3652, `burden`: 0.2894, `abpi`: 0.2434, `cimt`: 0.2434, `body`: 0.2171 |
| 14 | `92308` | Loss of immune escape mutations during persistent HC... | 92 / 1849 | 1.0000 | `hcv`: 0.4674, `viruses`: 0.3505, `escape`: 0.2921, `pregnancy`: 0.2337, `mutations`: 0.2084, `selective`: 0.1753 |
| 15 | `92499` | The journey of developing hematopoietic stem cells. | 47 / 1849 | 1.0000 | `hscs`: 0.6727, `developing`: 0.2177, `niches`: 0.1922, `stem`: 0.1918, `generate`: 0.1714, `hematopoietic`: 0.1714 |
| 16 | `97884` | The sacroiliac joint in the spondyloarthropathies. | 103 / 1849 | 1.0000 | `spa`: 0.4159, `sacroiliac`: 0.3466, `joints`: 0.2773, `arthritis`: 0.2773, `disease`: 0.1844, `specimens`: 0.1386 |
| 17 | `102662` | A rapid method for extraction of cotton (Gossypium s... | 43 / 1849 | 1.0000 | `cotton`: 0.3400, `procedure`: 0.3031, `genomic`: 0.2567, `isolation`: 0.2267, `pcr`: 0.2267, `rflp`: 0.2267 |
| 18 | `103007` | Cross sectional stature and weight reference curves ... | 57 / 1849 | 1.0000 | `curves`: 0.6567, `reference`: 0.2919, `weight`: 0.2189, `uk`: 0.2189, `stature`: 0.2189, `current`: 0.1952 |
| 19 | `104130` | The suture provides a niche for mesenchymal stem cel... | 66 / 1849 | 1.0000 | `bones`: 0.4365, `craniofacial`: 0.4365, `mscs`: 0.3118, `gli1`: 0.2494, `cells`: 0.2215, `stem`: 0.2074 |
| 20 | `106301` | Cardiac neural crest cells contribute to the dormant... | 91 / 1849 | 1.0000 | `neural`: 0.3488, `cells`: 0.3098, `cardiac`: 0.2790, `crest`: 0.2790, `derived`: 0.2107, `muscle`: 0.2093 |
| 21 | `116792` | The mammalian target of rapamycin signaling pathway ... | 95 / 1849 | 1.0000 | `mtor`: 0.4915, `epilepsy`: 0.2949, `epileptogenesis`: 0.2457, `kainate`: 0.2457, `s6`: 0.1966, `rapamycin`: 0.1966 |
| 22 | `118568` | Acute administration of recombinant Angiopoietin-1 a... | 131 / 1849 | 1.0000 | `sepsis`: 0.4099, `rhang`: 0.3586, `ang`: 0.2562, `endothelial`: 0.2284, `treated`: 0.2049, `organ`: 0.1537 |
| 23 | `120626` | Mechanisms linking obesity to insulin resistance and... | 57 / 1849 | 1.0000 | `insulin`: 0.5040, `resistance`: 0.3285, `diabetes`: 0.3024, `type`: 0.2283, `risk`: 0.2016, `obesity`: 0.1798 |
| 24 | `123859` | Tracking the fate of glomerular epithelial cells in ... | 88 / 1849 | 1.0000 | `podocytes`: 0.3305, `glomerular`: 0.3305, `serial`: 0.2479, `gfp`: 0.2479, `migration`: 0.1653, `parietal`: 0.1653 |
| 25 | `140874` | CTCF binding at the H19 imprinting control region me... | 84 / 1849 | 1.0000 | `ctcf`: 0.4676, `igf2`: 0.4208, `icr`: 0.2806, `region`: 0.2502, `h19`: 0.2338, `chromatin`: 0.1870 |
| 26 | `143251` | De novo assembly of a PML nuclear subcompartment occ... | 109 / 1849 | 1.0000 | `pml`: 0.3815, `apbs`: 0.3179, `nuclear`: 0.2543, `repair`: 0.2072, `dna`: 0.2001, `apb`: 0.1908 |
| 27 | `152245` | Effects of an opal termination codon preceding the n... | 137 / 1849 | 1.0000 | `codon`: 0.4822, `opal`: 0.4080, `nsp4`: 0.2968, `onnv`: 0.2597, `nsp3`: 0.2226, `virus`: 0.2115 |
| 28 | `153744` | Down-regulation of a host microRNA by a Herpesvirus ... | 64 / 1849 | 1.0000 | `27`: 0.2824, `mir`: 0.2824, `hsurs`: 0.2824, `mirnas`: 0.2824, `transformed`: 0.2824, `host`: 0.2518 |
| 29 | `159469` | HTRF: A Technology Tailored for Drug Discovery –A Re... | 153 / 1849 | 1.0000 | `htrf`: 0.4976, `technology`: 0.2823, `assays`: 0.1843, `drug`: 0.1843, `europium`: 0.1810, `donor`: 0.1810 |
| 30 | `164189` | Chk1 inhibits replication factory activation but all... | 72 / 1849 | 1.0000 | `replication`: 0.4303, `factories`: 0.3301, `origins`: 0.2641, `chk1`: 0.2641, `dormant`: 0.2355, `atr`: 0.1981 |

---

## 2. SentenceTransformer Document Embeddings (`SemanticSearch.doc_embeddings`)

- **Model:** `all-MiniLM-L6-v2`
- **Matrix Type:** `numpy.ndarray` (2D Dense Matrix)
- **Shape:** `(30, 384)` (`30` documents × `384` semantic dimensions)
- **Data Type:** `float32`
- **Normalization:** Unit-length vectors (L2 norm = `1.0` per document)

### Per-Document Embedding Vector Breakdown (All 30 Documents)

| # | Doc ID | Title | Shape | Min | Max | L2 Norm | First 8 Embedding Dimensions (`[d0 ... d7]`) |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---|
| 1 | `4983` | Microstructural development of human newborn ce... | `(384,)` | -0.1786 | 0.1443 | 1.0000 | `[0.0638, -0.0977, -0.0159, 0.0673, 0.0167, 0.0241, -0.0528, 0.0163, ...]` |
| 2 | `5836` | Induction of myelodysplasia by myeloid-derived ... | `(384,)` | -0.1558 | 0.1342 | 1.0000 | `[-0.0957, 0.0192, -0.0472, -0.0509, 0.0349, 0.0104, 0.0590, 0.0847, ...]` |
| 3 | `7912` | BC1 RNA, the transcript from a master gene for ... | `(384,)` | -0.1470 | 0.1214 | 1.0000 | `[-0.0858, -0.0305, 0.0183, -0.0131, -0.0174, 0.0033, 0.0270, -0.0391, ...]` |
| 4 | `18670` | The DNA Methylome of Human Peripheral Blood Mon... | `(384,)` | -0.1443 | 0.1426 | 1.0000 | `[-0.0314, 0.0337, -0.0825, -0.0642, -0.0010, -0.0140, -0.0737, 0.0055, ...]` |
| 5 | `19238` | The human myelin basic protein gene is included... | `(384,)` | -0.1313 | 0.1923 | 1.0000 | `[-0.0342, -0.0565, -0.0985, -0.0722, 0.0162, -0.0278, 0.0683, 0.0170, ...]` |
| 6 | `33370` | Targeting A20 Decreases Glioma Stem Cell Surviv... | `(384,)` | -0.1446 | 0.1328 | 1.0000 | `[-0.0378, -0.0319, -0.0001, -0.0508, -0.0327, 0.0598, -0.0627, -0.0439, ...]` |
| 7 | `36474` | Efficient targeting of expressed and silent gen... | `(384,)` | -0.1458 | 0.1616 | 1.0000 | `[-0.0665, -0.0053, -0.0341, -0.0191, 0.0610, -0.0379, -0.0241, -0.0288, ...]` |
| 8 | `54440` | Empirical Bayesian models for analysing molecul... | `(384,)` | -0.1674 | 0.1230 | 1.0000 | `[0.0262, -0.0522, -0.0623, -0.0344, 0.0512, 0.0338, 0.0063, 0.0579, ...]` |
| 9 | `70115` | Bayesian measures of model complexity and fit | `(384,)` | -0.1594 | 0.1352 | 1.0000 | `[-0.0182, -0.0616, -0.0079, 0.0670, 0.0866, -0.0667, 0.0214, 0.0559, ...]` |
| 10 | `70490` | Simplifying likelihood ratios | `(384,)` | -0.2194 | 0.1535 | 1.0000 | `[0.0518, -0.0142, -0.0368, -0.0029, 0.0206, -0.0503, -0.0275, 0.0877, ...]` |
| 11 | `72159` | induction of early IFN-inducible genes in the a... | `(384,)` | -0.1479 | 0.1528 | 1.0000 | `[-0.1137, -0.0809, -0.0486, 0.0079, 0.0482, 0.0634, 0.0456, 0.0917, ...]` |
| 12 | `79447` | Arteriolar function in visceral adipose tissue ... | `(384,)` | -0.1728 | 0.1356 | 1.0000 | `[0.0425, -0.0499, -0.0308, 0.0738, 0.0420, -0.0329, -0.0497, 0.0049, ...]` |
| 13 | `87758` | Common Carotid Intima Media Thickness and Ankle... | `(384,)` | -0.1665 | 0.1279 | 1.0000 | `[-0.0203, -0.0629, -0.0434, 0.0069, 0.0437, -0.0684, -0.0489, -0.0015, ...]` |
| 14 | `92308` | Loss of immune escape mutations during persiste... | `(384,)` | -0.1493 | 0.1430 | 1.0000 | `[-0.0587, -0.0152, -0.0237, -0.0175, 0.0747, 0.0430, -0.0203, 0.0732, ...]` |
| 15 | `92499` | The journey of developing hematopoietic stem ce... | `(384,)` | -0.1394 | 0.1628 | 1.0000 | `[-0.0260, -0.0585, -0.0478, -0.0078, -0.0501, 0.0304, -0.0496, 0.0521, ...]` |
| 16 | `97884` | The sacroiliac joint in the spondyloarthropathies. | `(384,)` | -0.1422 | 0.1509 | 1.0000 | `[0.0077, -0.0986, -0.0749, 0.0498, -0.0676, -0.0181, 0.0038, 0.0205, ...]` |
| 17 | `102662` | A rapid method for extraction of cotton (Gossyp... | `(384,)` | -0.1445 | 0.1655 | 1.0000 | `[-0.1142, 0.0115, -0.1088, -0.0191, 0.0542, 0.0358, -0.0696, -0.0017, ...]` |
| 18 | `103007` | Cross sectional stature and weight reference cu... | `(384,)` | -0.1596 | 0.1554 | 1.0000 | `[0.0172, -0.0309, -0.0206, 0.0427, 0.0022, 0.0280, -0.0677, 0.0706, ...]` |
| 19 | `104130` | The suture provides a niche for mesenchymal ste... | `(384,)` | -0.1512 | 0.1464 | 1.0000 | `[-0.1265, -0.0461, 0.0157, -0.0172, -0.0053, -0.0480, 0.0275, 0.0374, ...]` |
| 20 | `106301` | Cardiac neural crest cells contribute to the do... | `(384,)` | -0.1423 | 0.1458 | 1.0000 | `[-0.0548, -0.0901, -0.0259, 0.0404, 0.0214, 0.0023, -0.0528, -0.0220, ...]` |
| 21 | `116792` | The mammalian target of rapamycin signaling pat... | `(384,)` | -0.1381 | 0.1638 | 1.0000 | `[-0.0686, -0.0350, -0.0122, 0.0216, 0.0321, 0.0558, -0.0134, 0.0362, ...]` |
| 22 | `118568` | Acute administration of recombinant Angiopoieti... | `(384,)` | -0.1656 | 0.1765 | 1.0000 | `[0.0266, -0.0682, 0.0699, 0.0497, 0.0384, -0.0112, -0.0330, 0.1322, ...]` |
| 23 | `120626` | Mechanisms linking obesity to insulin resistanc... | `(384,)` | -0.1473 | 0.1415 | 1.0000 | `[-0.0297, 0.0164, -0.0302, 0.0957, 0.0117, 0.0337, -0.0017, 0.0159, ...]` |
| 24 | `123859` | Tracking the fate of glomerular epithelial cell... | `(384,)` | -0.1453 | 0.1227 | 1.0000 | `[0.0266, -0.1224, 0.0483, -0.0622, -0.0053, -0.0569, 0.0038, 0.0044, ...]` |
| 25 | `140874` | CTCF binding at the H19 imprinting control regi... | `(384,)` | -0.1420 | 0.1672 | 1.0000 | `[-0.0109, -0.0423, -0.0309, -0.0029, 0.0412, -0.0379, 0.0142, 0.0159, ...]` |
| 26 | `143251` | De novo assembly of a PML nuclear subcompartmen... | `(384,)` | -0.1665 | 0.1306 | 1.0000 | `[-0.1263, -0.0698, 0.0260, -0.0530, -0.0355, -0.0952, 0.0822, 0.0222, ...]` |
| 27 | `152245` | Effects of an opal termination codon preceding ... | `(384,)` | -0.1580 | 0.1591 | 1.0000 | `[-0.0511, -0.0305, -0.0156, -0.0474, 0.0337, 0.0249, -0.0069, -0.0639, ...]` |
| 28 | `153744` | Down-regulation of a host microRNA by a Herpesv... | `(384,)` | -0.1841 | 0.1447 | 1.0000 | `[-0.0305, -0.0100, -0.0284, 0.0182, 0.0285, 0.0590, 0.0050, -0.0272, ...]` |
| 29 | `159469` | HTRF: A Technology Tailored for Drug Discovery ... | `(384,)` | -0.1363 | 0.1471 | 1.0000 | `[0.0192, -0.0335, -0.0869, -0.0695, 0.0547, -0.0758, 0.0443, 0.1009, ...]` |
| 30 | `164189` | Chk1 inhibits replication factory activation bu... | `(384,)` | -0.1586 | 0.1809 | 1.0000 | `[-0.0981, -0.0566, -0.0295, 0.0036, 0.0830, -0.0557, -0.0635, -0.0456, ...]` |
