# TF-IDF Matrix & Document Embeddings (30 Documents)

## 1. TF-IDF Matrix (Shape: `30 × 1849`)
Each **row** is a document and each **column** is a word. Showing 8 sample word columns out of 1,849 total (`0.0000` means the word is not in that document):

| # | Doc ID | Title | `stem` | `cell` | `cells` | `development` | `dna` | `gene` | `obesity` | `virus` |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `4983` | Microstructural development of human ... | 0.0000 | 0.0000 | 0.0000 | 0.1035 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 2 | `5836` | Induction of myelodysplasia by myeloi... | 0.0439 | 0.0660 | 0.0880 | 0.1318 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 3 | `7912` | BC1 RNA, the transcript from a master... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.2615 | 0.0000 | 0.0000 |
| 4 | `18670` | The DNA Methylome of Human Peripheral... | 0.0000 | 0.0000 | 0.0840 | 0.0000 | 0.1191 | 0.0000 | 0.0000 | 0.0000 |
| 5 | `19238` | The human myelin basic protein gene i... | 0.0000 | 0.0680 | 0.0202 | 0.0000 | 0.0000 | 0.2442 | 0.0000 | 0.0000 |
| 6 | `33370` | Targeting A20 Decreases Glioma Stem C... | 0.1364 | 0.1025 | 0.0729 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 7 | `36474` | Efficient targeting of expressed and ... | 0.1128 | 0.0424 | 0.1883 | 0.0000 | 0.0000 | 0.1014 | 0.0000 | 0.0000 |
| 8 | `54440` | Empirical Bayesian models for analysi... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0291 | 0.0276 | 0.0000 | 0.0000 |
| 9 | `70115` | Bayesian measures of model complexity... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 10 | `70490` | Simplifying likelihood ratios | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 11 | `72159` | induction of early IFN-inducible gene... | 0.0000 | 0.0311 | 0.0276 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0506 |
| 12 | `79447` | Arteriolar function in visceral adipo... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.1133 | 0.0000 |
| 13 | `87758` | Common Carotid Intima Media Thickness... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 14 | `92308` | Loss of immune escape mutations durin... | 0.0000 | 0.0292 | 0.0259 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0476 |
| 15 | `92499` | The journey of developing hematopoiet... | 0.1918 | 0.0000 | 0.1281 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 16 | `97884` | The sacroiliac joint in the spondyloa... | 0.0000 | 0.0000 | 0.0308 | 0.0000 | 0.0436 | 0.0000 | 0.0000 | 0.0000 |
| 17 | `102662` | A rapid method for extraction of cott... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.2140 | 0.0000 | 0.0000 | 0.0000 |
| 18 | `103007` | Cross sectional stature and weight re... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 19 | `104130` | The suture provides a niche for mesen... | 0.2074 | 0.0312 | 0.2215 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 20 | `106301` | Cardiac neural crest cells contribute... | 0.0928 | 0.1046 | 0.3098 | 0.0000 | 0.0000 | 0.0417 | 0.0000 | 0.0000 |
| 21 | `116792` | The mammalian target of rapamycin sig... | 0.0000 | 0.0246 | 0.0000 | 0.0654 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 22 | `118568` | Acute administration of recombinant A... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 23 | `120626` | Mechanisms linking obesity to insulin... | 0.0000 | 0.0504 | 0.0895 | 0.1341 | 0.0000 | 0.0000 | 0.1798 | 0.0000 |
| 24 | `123859` | Tracking the fate of glomerular epith... | 0.0000 | 0.0413 | 0.1101 | 0.0550 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 25 | `140874` | CTCF binding at the H19 imprinting co... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0280 | 0.0000 | 0.0000 |
| 26 | `143251` | De novo assembly of a PML nuclear sub... | 0.0000 | 0.0000 | 0.0282 | 0.0000 | 0.2001 | 0.0000 | 0.0000 | 0.0000 |
| 27 | `152245` | Effects of an opal termination codon ... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0222 | 0.0000 | 0.2115 |
| 28 | `153744` | Down-regulation of a host microRNA by... | 0.0000 | 0.0941 | 0.1254 | 0.0000 | 0.0000 | 0.0563 | 0.0000 | 0.0000 |
| 29 | `159469` | HTRF: A Technology Tailored for Drug ... | 0.0000 | 0.0000 | 0.0000 | 0.0301 | 0.0285 | 0.0000 | 0.0000 | 0.0000 |
| 30 | `164189` | Chk1 inhibits replication factory act... | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0416 | 0.0000 | 0.0000 | 0.0000 |

---

## 2. SentenceTransformer Embeddings (Shape: `30 × 384`)
Model: `all-MiniLM-L6-v2`. Each **row** is a document and each **column** (`d0`–`d7`) is a semantic dimension out of 384 total:

| # | Doc ID | Title | `d0` | `d1` | `d2` | `d3` | `d4` | `d5` | `d6` | `d7` |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `4983` | Microstructural development of human ... | 0.0638 | -0.0977 | -0.0159 | 0.0673 | 0.0167 | 0.0241 | -0.0528 | 0.0163 |
| 2 | `5836` | Induction of myelodysplasia by myeloi... | -0.0957 | 0.0192 | -0.0472 | -0.0509 | 0.0349 | 0.0104 | 0.0590 | 0.0847 |
| 3 | `7912` | BC1 RNA, the transcript from a master... | -0.0858 | -0.0305 | 0.0183 | -0.0131 | -0.0174 | 0.0033 | 0.0270 | -0.0391 |
| 4 | `18670` | The DNA Methylome of Human Peripheral... | -0.0314 | 0.0337 | -0.0825 | -0.0642 | -0.0010 | -0.0140 | -0.0737 | 0.0055 |
| 5 | `19238` | The human myelin basic protein gene i... | -0.0342 | -0.0565 | -0.0985 | -0.0722 | 0.0162 | -0.0278 | 0.0683 | 0.0170 |
| 6 | `33370` | Targeting A20 Decreases Glioma Stem C... | -0.0378 | -0.0319 | -0.0001 | -0.0508 | -0.0327 | 0.0598 | -0.0627 | -0.0439 |
| 7 | `36474` | Efficient targeting of expressed and ... | -0.0665 | -0.0053 | -0.0341 | -0.0191 | 0.0610 | -0.0379 | -0.0241 | -0.0288 |
| 8 | `54440` | Empirical Bayesian models for analysi... | 0.0262 | -0.0522 | -0.0623 | -0.0344 | 0.0512 | 0.0338 | 0.0063 | 0.0579 |
| 9 | `70115` | Bayesian measures of model complexity... | -0.0182 | -0.0616 | -0.0079 | 0.0670 | 0.0866 | -0.0667 | 0.0214 | 0.0559 |
| 10 | `70490` | Simplifying likelihood ratios | 0.0518 | -0.0142 | -0.0368 | -0.0029 | 0.0206 | -0.0503 | -0.0275 | 0.0877 |
| 11 | `72159` | induction of early IFN-inducible gene... | -0.1137 | -0.0809 | -0.0486 | 0.0079 | 0.0482 | 0.0634 | 0.0456 | 0.0917 |
| 12 | `79447` | Arteriolar function in visceral adipo... | 0.0425 | -0.0499 | -0.0308 | 0.0738 | 0.0420 | -0.0329 | -0.0497 | 0.0049 |
| 13 | `87758` | Common Carotid Intima Media Thickness... | -0.0203 | -0.0629 | -0.0434 | 0.0069 | 0.0437 | -0.0684 | -0.0489 | -0.0015 |
| 14 | `92308` | Loss of immune escape mutations durin... | -0.0587 | -0.0152 | -0.0237 | -0.0175 | 0.0747 | 0.0430 | -0.0203 | 0.0732 |
| 15 | `92499` | The journey of developing hematopoiet... | -0.0260 | -0.0585 | -0.0478 | -0.0078 | -0.0501 | 0.0304 | -0.0496 | 0.0521 |
| 16 | `97884` | The sacroiliac joint in the spondyloa... | 0.0077 | -0.0986 | -0.0749 | 0.0498 | -0.0676 | -0.0181 | 0.0038 | 0.0205 |
| 17 | `102662` | A rapid method for extraction of cott... | -0.1142 | 0.0115 | -0.1088 | -0.0191 | 0.0542 | 0.0358 | -0.0696 | -0.0017 |
| 18 | `103007` | Cross sectional stature and weight re... | 0.0172 | -0.0309 | -0.0206 | 0.0427 | 0.0022 | 0.0280 | -0.0677 | 0.0706 |
| 19 | `104130` | The suture provides a niche for mesen... | -0.1265 | -0.0461 | 0.0157 | -0.0172 | -0.0053 | -0.0480 | 0.0275 | 0.0374 |
| 20 | `106301` | Cardiac neural crest cells contribute... | -0.0548 | -0.0901 | -0.0259 | 0.0404 | 0.0214 | 0.0023 | -0.0528 | -0.0220 |
| 21 | `116792` | The mammalian target of rapamycin sig... | -0.0686 | -0.0350 | -0.0122 | 0.0216 | 0.0321 | 0.0558 | -0.0134 | 0.0362 |
| 22 | `118568` | Acute administration of recombinant A... | 0.0266 | -0.0682 | 0.0699 | 0.0497 | 0.0384 | -0.0112 | -0.0330 | 0.1322 |
| 23 | `120626` | Mechanisms linking obesity to insulin... | -0.0297 | 0.0164 | -0.0302 | 0.0957 | 0.0117 | 0.0337 | -0.0017 | 0.0159 |
| 24 | `123859` | Tracking the fate of glomerular epith... | 0.0266 | -0.1224 | 0.0483 | -0.0622 | -0.0053 | -0.0569 | 0.0038 | 0.0044 |
| 25 | `140874` | CTCF binding at the H19 imprinting co... | -0.0109 | -0.0423 | -0.0309 | -0.0029 | 0.0412 | -0.0379 | 0.0142 | 0.0159 |
| 26 | `143251` | De novo assembly of a PML nuclear sub... | -0.1263 | -0.0698 | 0.0260 | -0.0530 | -0.0355 | -0.0952 | 0.0822 | 0.0222 |
| 27 | `152245` | Effects of an opal termination codon ... | -0.0511 | -0.0305 | -0.0156 | -0.0474 | 0.0337 | 0.0249 | -0.0069 | -0.0639 |
| 28 | `153744` | Down-regulation of a host microRNA by... | -0.0305 | -0.0100 | -0.0284 | 0.0182 | 0.0285 | 0.0590 | 0.0050 | -0.0272 |
| 29 | `159469` | HTRF: A Technology Tailored for Drug ... | 0.0192 | -0.0335 | -0.0869 | -0.0695 | 0.0547 | -0.0758 | 0.0443 | 0.1009 |
| 30 | `164189` | Chk1 inhibits replication factory act... | -0.0981 | -0.0566 | -0.0295 | 0.0036 | 0.0830 | -0.0557 | -0.0635 | -0.0456 |
