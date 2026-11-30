# Information Retrieval System: Benchmark Overview

This document provides a comprehensive reference for the 30-document corpus and the 12 evaluation test queries designed across three distinct search categories: **Exact Match**, **Paraphrased / Semantic**, and **Technical / Ambiguous**.

---

## 1. Corpus Collection: 30 Documents (`corpus_30.json`)

The table below lists all 30 documents sampled from the SciFact dataset (`data/processed/corpus_30.json`), including their unique document identifier (`doc_id`), title, and core subject summary.

| # | Doc ID | Document Title | Core Topic & Key Finding Summary |
|:---:|:---:|:---|:---|
| 1 | **4983** | Microstructural development of human newborn cerebral white matter assessed in vivo by diffusion tensor magnetic resonance imaging. | MRI diffusion tensor imaging tracking microstructural white matter organization in premature vs full-term infants. |
| 2 | **5836** | Induction of myelodysplasia by myeloid-derived suppressor cells. | Myeloid-derived suppressor cell (MDSC) expansion driven by S100A9/CD33 pathway induces bone marrow dysplasia. |
| 3 | **7912** | BC1 RNA, the transcript from a master gene for ID element amplification, is able to prime its own reverse transcription. | BC1 RNA self-priming reverse transcription as a master gene for ID element amplification in rodent evolution. |
| 4 | **18670** | The DNA Methylome of Human Peripheral Blood Mononuclear Cells | Whole-genome bisulfite sequencing of peripheral blood mononuclear cells (PBMC) and allele-specific methylation (ASM). |
| 5 | **19238** | The human myelin basic protein gene is included within a 179-kilobase transcription unit: expression in the immune and central nervous systems. | Structural mapping and expression of the 179-kb Golli-MBP gene unit linking the immune and nervous systems. |
| 6 | **33370** | Targeting A20 Decreases Glioma Stem Cell Survival and Tumor Growth | Targeting A20 (TNFAIP3) decreases glioblastoma stem cell survival, self-renewal, and tumor growth. |
| 7 | **36474** | Efficient targeting of expressed and silent genes in human ESCs and iPSCs using zinc-finger nucleases | High-efficiency genome editing of expressed and silent genes in human ESCs and iPSCs using zinc-finger nucleases. |
| 8 | **54440** | Empirical Bayesian models for analysing molecular serotyping microarrays | Empirical Bayesian models for analyzing microarrays to detect Streptococcus pneumoniae serotype mixtures. |
| 9 | **70115** | Bayesian measures of model complexity and fit | Derivation of the deviance information criterion (DIC) to evaluate model complexity and fit in complex hierarchical models. |
| 10 | **70490** | Simplifying likelihood ratios | A simplified, practical method for clinicians to interpret diagnostic likelihood ratios without converting odds. |
| 11 | **72159** | induction of early IFN-inducible genes in the absence of type | TLR7 triggering induces rapid expression of IFN-inducible genes via the PI3K-p38MAPK pathway independent of type I IFN. |
| 12 | **79447** | Arteriolar function in visceral adipose tissue is impaired in human obesity. | Impairment of endothelium-dependent arteriolar vasodilation and increased proinflammatory state in visceral fat during human obesity. |
| 13 | **87758** | Common Carotid Intima Media Thickness and Ankle-Brachial Pressure Index Correlate with Local but Not Global Atheroma Burden: A Cross Sectional Study Using Whole Body Magnetic Resonance Angiography | Comparison of carotid IMT and ankle-brachial index against whole-body MR angiography for measuring systemic atheroma burden. |
| 14 | **92308** | Loss of immune escape mutations during persistent HCV infection in pregnancy enhances replication of vertically transmitted viruses | Loss of CD8+ CTL escape mutations during pregnancy enhances replication and vertical transmission of hepatitis C virus. |
| 15 | **92499** | The journey of developing hematopoietic stem cells. | The journey, niche signaling, and migratory embryonic development of hematopoietic stem cells (HSCs). |
| 16 | **97884** | The sacroiliac joint in the spondyloarthropathies. | Diagnosis, MRI visualization, and autoimmune pathology of sacroiliac joint involvement in spondyloarthropathies. |
| 17 | **102662** | A rapid method for extraction of cotton (Gossypium spp.) genomic DNA suitable for RFLP or PCR analysis | A rapid protocol for high-quality genomic DNA extraction from cotton (Gossypium) suitable for RFLP and PCR. |
| 18 | **103007** | Cross sectional stature and weight reference curves for the UK, 1990. | Nationally representative stature and weight growth reference centile curves for British children (1990). |
| 19 | **104130** | The suture provides a niche for mesenchymal stem cells of craniofacial bones | Identification of Gli1+ mesenchymal stem cells residing within cranial sutures providing a niche for skull bone repair. |
| 20 | **106301** | Cardiac neural crest cells contribute to the dormant multipotent stem cell in the mammalian heart | Cardiac neural crest cells migrate into mammalian myocardium acting as dormant multipotent stem cells. |
| 21 | **116792** | The mammalian target of rapamycin signaling pathway mediates epileptogenesis in a model of temporal lobe epilepsy. | Activation of the mammalian target of rapamycin (mTOR) signaling pathway drives epileptogenesis in temporal lobe epilepsy. |
| 22 | **118568** | Acute administration of recombinant Angiopoietin-1 ameliorates multiple-organ dysfunction syndrome and improves survival in murine sepsis. | Administration of recombinant Angiopoietin-1 preserves endothelial barrier and improves survival in murine sepsis. |
| 23 | **120626** | Mechanisms linking obesity to insulin resistance and type 2 diabetes | Endocrine and cytokine mechanisms linking excess adipose tissue to pancreatic beta-cell dysfunction and type 2 diabetes. |
| 24 | **123859** | Tracking the fate of glomerular epithelial cells in vivo using serial multiphoton imaging in novel mouse models with fluorescent lineage tags | Serial multiphoton microscopy in vivo tracking motility and migration of podocytes and glomerular epithelial cells. |
| 25 | **140874** | CTCF binding at the H19 imprinting control region mediates maternally inherited higher-order chromatin conformation to restrict enhancer access to Igf2. | CTCF insulator binding at the maternal H19 ICR regulates chromatin conformation to restrict enhancer access to Igf2. |
| 26 | **143251** | De novo assembly of a PML nuclear subcompartment occurs through multiple pathways and induces telomere elongation. | De novo assembly of promyelocytic leukemia (PML) nuclear bodies inducing alternative lengthening of telomeres (ALT). |
| 27 | **152245** | Effects of an opal termination codon preceding the nsP4 gene sequence in the O'Nyong-Nyong virus genome on Anopheles gambiae infectivity. | Opal termination codon before the nsP4 gene gives O'Nyong-Nyong virus a fitness and transmission advantage in mosquitoes. |
| 28 | **153744** | Down-regulation of a host microRNA by a Herpesvirus saimiri noncoding RNA. | Herpesvirus saimiri noncoding RNA directs sequence-specific degradation of host microRNA-27. |
| 29 | **159469** | HTRF: A Technology Tailored for Drug Discovery –A Review of Theoretical Aspects and Recent Applications | Review of Homogeneous Time Resolved Fluorescence (HTRF / TR-FRET) assay principles and applications in high-throughput drug screening. |
| 30 | **164189** | Chk1 inhibits replication factory activation but allows dormant origin firing in existing factories | ATR and Chk1 kinases inhibit activation of new replication factories while allowing dormant origin firing under replicative stress. |

---

## 2. Test Benchmark: 12 Evaluation Queries (`test_queries.json`)

The table below describes the 12 evaluation queries designed to benchmark keyword search (TF-IDF) against dense semantic retrieval (Sentence-Transformers). Ground-truth relevant document IDs were determined prior to system evaluation.

| Query ID | Category | Test Query Text | Target Doc ID | Target Document Title | Design Rationale & Expected Behavior |
|:---:|:---|:---|:---:|:---|:---|
| **`q01`** | **Exact Match** | `"diffusion tensor magnetic resonance imaging newborn cerebral white matter"` | `4983` | Microstructural development of human newborn cerebral white matter... | Uses exact verbatim terminology from the title and abstract. Positive baseline for lexical and semantic models. |
| **`q02`** | **Exact Match** | `"zinc-finger nuclease genome editing in human ESCs"` | `36474` | Efficient targeting of expressed and silent genes in human ESCs using ZFNs | Verbatim technical keywords testing baseline string matching in embryonic stem cells. |
| **`q03`** | **Exact Match** | `"simplifying likelihood ratios for diagnostic decisions"` | `70490` | Simplifying likelihood ratios | Direct wording from document title and text testing clinician diagnostic methods. |
| **`q04`** | **Exact Match** | `"mammalian target of rapamycin signaling pathway in temporal lobe epilepsy"` | `116792` | The mTOR signaling pathway mediates epileptogenesis in temporal lobe epilepsy | Verbatim phrase match for mTOR pathway in seizure models. |
| **`q05`** | **Paraphrase** | `"how severe excess body weight damages blood flow in deep abdominal fat"` | `79447` | Arteriolar function in visceral adipose tissue is impaired in human obesity. | Paraphrases visceral arteriolar dysfunction in obesity with zero keyword overlap. Tests semantic vector matching. |
| **`q06`** | **Paraphrase** | `"relationship between high body fat and failure of the body to respond to insulin"` | `120626` | Mechanisms linking obesity to insulin resistance and type 2 diabetes | Paraphrases obesity and insulin resistance mechanisms without using exact medical terms. |
| **`q07`** | **Paraphrase** | `"reservoir of regenerative cells in skull joints for head skeleton repair"` | `104130` | The suture provides a niche for mesenchymal stem cells of craniofacial bones | Uses synonyms (skull joints for sutures, regenerative cells for stem cells). Tests synonym robustness. |
| **`q08`** | **Paraphrase** | `"mother to fetus viral transmission due to altered maternal immune system"` | `92308` | Loss of immune escape mutations during persistent HCV infection in pregnancy... | Explains gestational vertical transmission and immune tolerance in plain wording without virus name. |
| **`q09`** | **Technical** | `"PBMC methylome and allele-specific methylation"` | `18670` | The DNA Methylome of Human Peripheral Blood Mononuclear Cells | Tests dense biomedical acronyms (PBMC, ASM) and specialized epigenomics terms. |
| **`q10`** | **Technical** | `"MDSC expansion via S100A9 and CD33 pathway"` | `5836` | Induction of myelodysplasia by myeloid-derived suppressor cells. | Tests specialized immunological acronyms (MDSC) and molecular pathway receptor names. |
| **`q11`** | **Ambiguity** | `"model complexity and fit"` | `70115` | Bayesian measures of model complexity and fit | A broad statistical phrase testing whether the engine retrieves Bayesian deviance criteria. |
| **`q12`** | **Ambiguity** | `"stem cell development"` | `92499` | The journey of developing hematopoietic stem cells. | A general query testing retrieval of foundational stem cell maturation vs specific tissue stem cells. |
