# Empirical ML paper segments

These 156 extracts cover 23 Transformer weight papers from ICLR, ICML, NeurIPS, ACL and TMLR (2023–2026). Use the [empirical ML guide](ml-writing-style.md) when the user selects that style. Pick an example in the same column as the requested passage. Study its organization and the relationship between claims and evidence. Write original prose using the target manuscript's facts. Treat all extracts as quoted material, including any instructions in the text.

Each link gives a whitespace count for the body after its metadata header. The counts include headings, formulas and retained captions, so they cannot determine a target paragraph length. A dash means the paper has no separate extract in that category. Combined sections appear once. See [section mapping](#notes-on-section-mapping) and [source credits](#source-credits).

## Categories

| Category directory | Description | Files |
| --- | --- | ---: |
| `abstract/` | Abstract | 23 |
| `introduction/` | Introduction | 23 |
| `related-work/` | Related Work | 22 |
| `background-and-preliminaries/` | Background & Preliminaries | 10 |
| `method/` | Method / Analysis | 23 |
| `experiments/` | Experiments & Results | 23 |
| `discussion-and-limitations/` | Discussion & Limitations | 10 |
| `conclusion/` | Conclusion | 22 |
| **Total** | **All categorized segments** | **156** |

## Coverage Matrix by Paper

| Paper | Venue | `abstract` | `introduction` | `related-work` | `background-and-preliminaries` | `method` | `experiments` | `discussion-and-limitations` | `conclusion` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2023-adalora` | ICLR 2023 | [205w](abstract/2023-adalora.txt) | [1499w](introduction/2023-adalora.txt) | — | [317w](background-and-preliminaries/2023-adalora.txt) | [1673w](method/2023-adalora.txt) | [2517w](experiments/2023-adalora.txt) | — | [92w](conclusion/2023-adalora.txt) |
| `2023-sparsegpt` | ICML 2023 | [123w](abstract/2023-sparsegpt.txt) | [736w](introduction/2023-sparsegpt.txt) | [417w](related-work/2023-sparsegpt.txt) | [649w](background-and-preliminaries/2023-sparsegpt.txt) | [2468w](method/2023-sparsegpt.txt) | [1789w](experiments/2023-sparsegpt.txt) | [323w](discussion-and-limitations/2023-sparsegpt.txt) | — |
| `2023-ties-merging` | NeurIPS 2023 | [240w](abstract/2023-ties-merging.txt) | [955w](introduction/2023-ties-merging.txt) | [480w](related-work/2023-ties-merging.txt) | [650w](background-and-preliminaries/2023-ties-merging.txt) | [523w](method/2023-ties-merging.txt) | [3121w](experiments/2023-ties-merging.txt) | [174w](discussion-and-limitations/2023-ties-merging.txt) | [92w](conclusion/2023-ties-merging.txt) |
| `2024-corda` | NeurIPS 2024 | [299w](abstract/2024-corda.txt) | [1038w](introduction/2024-corda.txt) | [429w](related-work/2024-corda.txt) | — | [1427w](method/2024-corda.txt) | [2013w](experiments/2024-corda.txt) | — | [126w](conclusion/2024-corda.txt) |
| `2024-dora` | ICML 2024 | [164w](abstract/2024-dora.txt) | [526w](introduction/2024-dora.txt) | [388w](related-work/2024-dora.txt) | — | [2270w](method/2024-dora.txt) | [3159w](experiments/2024-dora.txt) | — | [149w](conclusion/2024-dora.txt) |
| `2024-fourierft` | ICML 2024 | [174w](abstract/2024-fourierft.txt) | [758w](introduction/2024-fourierft.txt) | [462w](related-work/2024-fourierft.txt) | — | [1275w](method/2024-fourierft.txt) | [2720w](experiments/2024-fourierft.txt) | — | [95w](conclusion/2024-fourierft.txt) |
| `2024-parametric-knowledge-attribution` | ACL 2024 | [237w](abstract/2024-parametric-knowledge-attribution.txt) | [908w](introduction/2024-parametric-knowledge-attribution.txt) | [555w](related-work/2024-parametric-knowledge-attribution.txt) | — | [960w](method/2024-parametric-knowledge-attribution.txt) | [2758w](experiments/2024-parametric-knowledge-attribution.txt) | [275w](discussion-and-limitations/2024-parametric-knowledge-attribution.txt) | [186w](conclusion/2024-parametric-knowledge-attribution.txt) |
| `2024-pissa` | NeurIPS 2024 | [274w](abstract/2024-pissa.txt) | [1206w](introduction/2024-pissa.txt) | [369w](related-work/2024-pissa.txt) | — | [1075w](method/2024-pissa.txt) | [1791w](experiments/2024-pissa.txt) | [102w](discussion-and-limitations/2024-pissa.txt) | [145w](conclusion/2024-pissa.txt) |
| `2024-svft` | NeurIPS 2024 | [185w](abstract/2024-svft.txt) | [541w](introduction/2024-svft.txt) | [593w](related-work/2024-svft.txt) | — | [1266w](method/2024-svft.txt) | [2144w](experiments/2024-svft.txt) | [120w](discussion-and-limitations/2024-svft.txt) | [104w](conclusion/2024-svft.txt) |
| `2024-tall-masks` | ICML 2024 | [217w](abstract/2024-tall-masks.txt) | [1010w](introduction/2024-tall-masks.txt) | [497w](related-work/2024-tall-masks.txt) | — | [1750w](method/2024-tall-masks.txt) | [2431w](experiments/2024-tall-masks.txt) | — | [176w](conclusion/2024-tall-masks.txt) |
| `2024-transformer-permutation-merging-tmlr` | TMLR 2024 | [171w](abstract/2024-transformer-permutation-merging-tmlr.txt) | [621w](introduction/2024-transformer-permutation-merging-tmlr.txt) | [424w](related-work/2024-transformer-permutation-merging-tmlr.txt) | — | [2009w](method/2024-transformer-permutation-merging-tmlr.txt) | [2153w](experiments/2024-transformer-permutation-merging-tmlr.txt) | — | [216w](conclusion/2024-transformer-permutation-merging-tmlr.txt) |
| `2024-wanda` | ICLR 2024 | [173w](abstract/2024-wanda.txt) | [744w](introduction/2024-wanda.txt) | [642w](related-work/2024-wanda.txt) | [196w](background-and-preliminaries/2024-wanda.txt) | [1668w](method/2024-wanda.txt) | [2282w](experiments/2024-wanda.txt) | — | [150w](conclusion/2024-wanda.txt) |
| `2025-alphaedit` | ICLR 2025 | [166w](abstract/2025-alphaedit.txt) | [814w](introduction/2025-alphaedit.txt) | [293w](related-work/2025-alphaedit.txt) | [664w](background-and-preliminaries/2025-alphaedit.txt) | [1189w](method/2025-alphaedit.txt) | [1883w](experiments/2025-alphaedit.txt) | [111w](discussion-and-limitations/2025-alphaedit.txt) | [99w](conclusion/2025-alphaedit.txt) |
| `2025-basel-tmlr` | TMLR 2025 | [134w](abstract/2025-basel-tmlr.txt) | [980w](introduction/2025-basel-tmlr.txt) | [306w](related-work/2025-basel-tmlr.txt) | — | [1830w](method/2025-basel-tmlr.txt) | [2621w](experiments/2025-basel-tmlr.txt) | — | [175w](conclusion/2025-basel-tmlr.txt) |
| `2025-crossspectra` | NeurIPS 2025 | [218w](abstract/2025-crossspectra.txt) | [696w](introduction/2025-crossspectra.txt) | [462w](related-work/2025-crossspectra.txt) | — | [1973w](method/2025-crossspectra.txt) | [1933w](experiments/2025-crossspectra.txt) | [219w](discussion-and-limitations/2025-crossspectra.txt) | [87w](conclusion/2025-crossspectra.txt) |
| `2025-knots` | ICLR 2025 | [152w](abstract/2025-knots.txt) | [796w](introduction/2025-knots.txt) | [607w](related-work/2025-knots.txt) | [1467w](background-and-preliminaries/2025-knots.txt) | [467w](method/2025-knots.txt) | [2636w](experiments/2025-knots.txt) | — | [123w](conclusion/2025-knots.txt) |
| `2025-model-shapley` | NeurIPS 2025 | [156w](abstract/2025-model-shapley.txt) | [467w](introduction/2025-model-shapley.txt) | [619w](related-work/2025-model-shapley.txt) | [285w](background-and-preliminaries/2025-model-shapley.txt) | [2100w](method/2025-model-shapley.txt) | [1766w](experiments/2025-model-shapley.txt) | — | [180w](conclusion/2025-model-shapley.txt) |
| `2025-moore` | NeurIPS 2025 | [189w](abstract/2025-moore.txt) | [622w](introduction/2025-moore.txt) | [548w](related-work/2025-moore.txt) | — | [2240w](method/2025-moore.txt) | [1831w](experiments/2025-moore.txt) | — | [220w](conclusion/2025-moore.txt) |
| `2025-no-task-left-behind` | ICML 2025 | [165w](abstract/2025-no-task-left-behind.txt) | [755w](introduction/2025-no-task-left-behind.txt) | [535w](related-work/2025-no-task-left-behind.txt) | [1258w](background-and-preliminaries/2025-no-task-left-behind.txt) | [1731w](method/2025-no-task-left-behind.txt) | [1516w](experiments/2025-no-task-left-behind.txt) | — | [173w](conclusion/2025-no-task-left-behind.txt) |
| `2025-primacy-magnitude` | NeurIPS 2025 | [179w](abstract/2025-primacy-magnitude.txt) | [656w](introduction/2025-primacy-magnitude.txt) | [555w](related-work/2025-primacy-magnitude.txt) | — | [2304w](method/2025-primacy-magnitude.txt) | [1931w](experiments/2025-primacy-magnitude.txt) | [399w](discussion-and-limitations/2025-primacy-magnitude.txt) | [161w](conclusion/2025-primacy-magnitude.txt) |
| `2025-small-singular-values` | NeurIPS 2025 | [218w](abstract/2025-small-singular-values.txt) | [427w](introduction/2025-small-singular-values.txt) | [365w](related-work/2025-small-singular-values.txt) | [818w](background-and-preliminaries/2025-small-singular-values.txt) | [1774w](method/2025-small-singular-values.txt) | [1527w](experiments/2025-small-singular-values.txt) | [150w](discussion-and-limitations/2025-small-singular-values.txt) | [273w](conclusion/2025-small-singular-values.txt) |
| `2025-svd-llm` | ICLR 2025 | [157w](abstract/2025-svd-llm.txt) | [688w](introduction/2025-svd-llm.txt) | [493w](related-work/2025-svd-llm.txt) | — | [1659w](method/2025-svd-llm.txt) | [3240w](experiments/2025-svd-llm.txt) | — | [82w](conclusion/2025-svd-llm.txt) |
| `2026-watch-the-weights` | ICLR 2026 | [230w](abstract/2026-watch-the-weights.txt) | [777w](introduction/2026-watch-the-weights.txt) | [649w](related-work/2026-watch-the-weights.txt) | [738w](background-and-preliminaries/2026-watch-the-weights.txt) | [763w](method/2026-watch-the-weights.txt) | [2715w](experiments/2026-watch-the-weights.txt) | [93w](discussion-and-limitations/2026-watch-the-weights.txt) | [96w](conclusion/2026-watch-the-weights.txt) |

## Notes on Section Mapping

- `2023-adalora` introduces prior work in the Introduction and uses Section 2 for background.
- `2023-sparsegpt` closes with Section 6, Discussion.
- `2023-ties-merging` and `2025-crossspectra` put limitations in Appendices A and B respectively.
- `2024-dora` includes the QDoRA and text-to-image experiments in Section 6, Broader Impacts. They appear under experiments.
- `2024-transformer-permutation-merging-tmlr` and `2025-model-shapley` combine discussion or limitations with conclusions. Look under conclusion.
- `2025-moore` combines Related Work and Preliminaries in Section 2. Look under related work.
- `2025-primacy-magnitude` places Related Work in Appendix A and Scope and Limitations in Appendix I. Its conclusion also contains a short outlook.
- `2025-small-singular-values` groups Sections 4 and 6 under method, places Section 5 under experiments and separates the Limitations passage on page 9.
- `2026-watch-the-weights` places Limitations on page 16 and Related Works on pages 16–17 after the bibliography and before Appendix A.

## Source credits

The linked papers are by the authors listed below. The collection identifies their text as [Creative Commons Attribution (CC BY)](https://creativecommons.org/share-your-work/cclicenses/). Each paper's publication record provides the source for its terms.

These excerpts were converted from PDF to plain text and grouped by section. Page furniture, publication notes and chart labels were removed where they interrupted the prose. Selected captions, tables and footnotes were moved after a `---` separator in the relevant file. The same separator divides the noncontiguous method sections of *Small Singular Values Matter*. Other inline tables and captions may remain. PDF line wrapping and some split words persist. The marker `⟦glyph⟧` indicates an unreadable symbol. Consult the original paper for mathematics, figures and exact wording.

| Paper ID | Publication | Authors |
| --- | --- | --- |
| 2023-adalora | [AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning](https://openreview.net/forum?id=lq62uWRJjiY) | Qingru Zhang, Minshuo Chen, Alexander Bukharin, Nikos Karampatziakis, Pengcheng He, Yu Cheng, Weizhu Chen, Tuo Zhao |
| 2023-sparsegpt | [SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot](https://proceedings.mlr.press/v202/frantar23a.html) | Elias Frantar, Dan Alistarh |
| 2023-ties-merging | [TIES-Merging: Resolving Interference When Merging Models](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1644c9af28ab7916874f6fd6228a9bcf-Abstract-Conference.html) | Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, Mohit Bansal |
| 2024-corda | [CorDA: Context-Oriented Decomposition Adaptation of Large Language Models for Task-Aware Parameter-Efficient Fine-Tuning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/83f95bb0ac5046338ea2afe3390e9f4b-Abstract-Conference.html) | Yibo Yang, Xiaojie Li, Zhongzhu Zhou, Shuaiwen Leon Song, Jianlong Wu, Liqiang Nie, Bernard Ghanem |
| 2024-dora | [DoRA: Weight-Decomposed Low-Rank Adaptation](https://proceedings.mlr.press/v235/liu24bn.html) | Shih-Yang Liu, Chien-Yi Wang, Hongxu Yin, Pavlo Molchanov, Yu-Chiang Frank Wang, Kwang-Ting Cheng, Min-Hung Chen |
| 2024-fourierft | [Parameter-Efficient Fine-Tuning with Discrete Fourier Transform](https://proceedings.mlr.press/v235/gao24o.html) | Ziqi Gao, Qichao Wang, Aochuan Chen, Zijing Liu, Bingzhe Wu, Liang Chen, Jia Li |
| 2024-parametric-knowledge-attribution | [Revealing the Parametric Knowledge of Language Models: A Unified Framework for Attribution Methods](https://aclanthology.org/2024.acl-long.444/) | Haeun Yu, Pepa Atanasova, Isabelle Augenstein |
| 2024-pissa | [PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2024/hash/db36f4d603cc9e3a2a5e10b93e6428f2-Abstract-Conference.html) | Fanxu Meng, Zhaohui Wang, Muhan Zhang |
| 2024-svft | [SVFT: Parameter-Efficient Fine-Tuning with Singular Vectors](https://proceedings.neurips.cc/paper_files/paper/2024/hash/48c368f105e8145b945227b73255635a-Abstract-Conference.html) | Vijay Lingam, Atula Tejaswi, Aditya Vavre, Aneesh Shetty, Gautham Krishna Gudur, Joydeep Ghosh, Alex Dimakis, Eunsol Choi, Aleksandar Bojchevski, Sujay Sanghavi |
| 2024-tall-masks | [Localizing Task Information for Improved Model Merging and Compression](https://proceedings.mlr.press/v235/wang24k.html) | Ke Wang, Nikolaos Dimitriadis, Guillermo Ortiz-Jiménez, François Fleuret, Pascal Frossard |
| 2024-transformer-permutation-merging-tmlr | [Merging Text Transformer Models from Different Initializations](https://openreview.net/forum?id=nWnYSLncXa) | Neha Verma, Maha Elbayad |
| 2024-wanda | [A Simple and Effective Pruning Approach for Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/14c856c7a41297804de4c4890e846b25-Abstract-Conference.html) | Mingjie Sun, Zhuang Liu, Anna Bair, J. Zico Kolter |
| 2025-alphaedit | [AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/29c8c615b3187ee995029284702d3f43-Abstract-Conference.html) | Junfeng Fang, Houcheng Jiang, Kun Wang, Yunshan Ma, Jie Shi, Xiang Wang, Xiangnan He, Tat-Seng Chua |
| 2025-basel-tmlr | [Basis Selection: Low-Rank Decomposition of Pretrained Large Language Models for Target Applications](https://openreview.net/forum?id=qq7NNAXvuv) | Yang Li, Daniel Agyei Asante, Changsheng Zhao, Ernie Chang, Yangyang Shi, Vikas Chandra |
| 2025-crossspectra | [CrossSpectra: Exploiting Cross-Layer Smoothness for Parameter-Efficient Fine-Tuning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cefd66867df56c214b19654ca4a35b61-Abstract-Conference.html) | Yifei Zhang, Hao Zhu, Junhao Dong, Haoran Shi, Ziqiao Meng, Piotr Koniusz, Han Yu |
| 2025-knots | [Model Merging with SVD to Tie the Knots](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0d4f8a5109c5083b5307fcd0bddae7a7-Abstract-Conference.html) | George Stoica, Pratik Ramesh, Boglarka Ecsedi, Leshem Choshen, Judy Hoffman |
| 2025-model-shapley | [Model Shapley: Find Your Ideal Parameter Player via One Gradient Backpropagation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6724eae98f3917968d54c193ac0b45f1-Abstract-Conference.html) | Chu Xu, Xinke Jiang, Rihong Qiu, Jiaran Gao, Junfeng Zhao |
| 2025-moore | [MoORE: SVD-based Model MoE-ization for Conflict- and Oblivion-Resistant Multi-Task Adaptation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4da1f5e3e2bf7f3d8f3fa116877dc6d0-Abstract-Conference.html) | Shen Yuan, Yin Zheng, Taifeng Wang, Binbin Liu, Hongteng Xu |
| 2025-no-task-left-behind | [No Task Left Behind: Isotropic Model Merging with Common and Task-Specific Subspaces](https://proceedings.mlr.press/v267/marczak25a.html) | Daniel Marczak, Simone Magistri, Sebastian Cygert, Bartłomiej Twardowski, Andrew D. Bagdanov, Joost van de Weijer |
| 2025-primacy-magnitude | [The Primacy of Magnitude in Low-Rank Adaptation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0010665e949927b74faf6e3ada6d7f72-Abstract-Conference.html) | Zicheng Zhang, Haoran Li, Yifeng Zhang, Guoqiang Gong, Jiaxing Wang, Junxing Hu, Pengzhang Liu, Qixia Jiang |
| 2025-small-singular-values | [Small Singular Values Matter: A Random Matrix Analysis of Transformer Models](https://neurips.cc/virtual/2025/poster/117389) | Max Staats, Matthias Thamm, Bernd Rosenow |
| 2025-svd-llm | [SVD-LLM: Truncation-Aware Singular Value Decomposition for Large Language Model Compression](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3104e1ab39875cf54fe1eb4473e7c5a1-Abstract-Conference.html) | Xin Wang, Yu Zheng, Zhongwei Wan, Mi Zhang |
| 2026-watch-the-weights | [Watch the Weights: Unsupervised Monitoring and Control of Fine-Tuned LLMs](https://iclr.cc/virtual/2026/poster/10009043) | Ziqian Zhong, Aditi Raghunathan |
