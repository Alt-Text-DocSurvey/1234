<div align="center">

# Alt-Text Generation for Documents: A Survey

**Subrata Pramanik\*** [![ORCID](https://img.shields.io/badge/ORCID-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0001-5676-4312), **Vivek Vishwakarma** [![ORCID](https://img.shields.io/badge/ORCID-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-1968-1141), **Amritansh Maurya** [![ORCID](https://img.shields.io/badge/ORCID-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0001-8605-6990), **Mohammed Javed** [![ORCID](https://img.shields.io/badge/ORCID-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-3019-7401), **David Doermann** [![ORCID](https://img.shields.io/badge/ORCID-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0003-1639-4561)

Indian Institute of Information Technology Allahabad · University at Buffalo

*Submitted to IEEE Transactions on Visualization and Computer Graphics (TVCG)*

[![Paper](https://img.shields.io/badge/Paper-under%20review-blue.svg)](#citation)
[![Studies](https://img.shields.io/badge/Studies%20reviewed-226-success.svg)](#survey-methodology)
[![References](https://img.shields.io/badge/References-246-orange.svg)](#references)
[![iMeDIA Lab](https://img.shields.io/badge/Lab-iMeDIA-blue.svg)](https://imedia.iiita.ac.in/)

<img src="./figures/overview.png" width="62%">

</div>

This is the companion repository of **Alt-Text Generation for Documents: A Survey**, a systematic survey of methods, datasets, systems, and evaluation practices that generate text alternatives (alt text) for document visuals: natural images, charts, tables, diagrams, and mathematical formulas. Every table of the paper is reproduced below with clickable links, together with the complete search record that produced the corpus.

## 🔥 News

- **2026/12** — Introduced the **FRUiT framework** (Faithfulness, Relevance, Usability, Trust) for evaluating generated alt text.
- **2026/12** — Survey submitted to IEEE TVCG; repository released with all tables, figures, and the search record.

## Abstract

Charts, tables, diagrams, formulas, and photographs carry much of the content of scientific, educational, and public documents, yet readers who are blind or have low vision (BLV) can reach this content only through text alternatives, which are usually missing or inadequate. Vision–language models now make it possible to generate such alternatives automatically, but whether the generated text is faithful, relevant, and usable remains unclear, and the relevant research is spread across accessibility, visualization, natural language processing, computer vision, and document analysis. This paper provides a systematic survey of alt-text generation for document visuals, built on 492 candidate publications from 25 venues, including: (1) the background that defines alt text and distinguishes it from captions; (2) the datasets used to train and assess generators; (3) the review and categorization of methods for natural images, charts, tables, diagrams, and formulas, and of systems that act when documents are authored, remediated, or read; (4) the evaluation practices, their failure modes, and the FRUiT framework (Faithfulness, Relevance, Usability, Trust) for evaluation; (5) a comparison that yields five cross-study findings and a guide for choosing an approach; and (6) open challenges and research directions toward descriptions that BLV readers can trust.

## Five Findings at a Glance

<p align="center"><img src="./figures/five_findings.png" width="62%"></p>

| | Finding |
|:---|:---|
| **F1** | For structural visuals, explicit structure matters more than model scale. |
| **F2** | Document context is the most underused input. |
| **F3** | Fluent output hides errors from the readers least able to detect them. |
| **F4** | Current evidence does not support a general ranking of methods. |
| **F5** | Research attention decreases as structural complexity increases. |

## Reader's Guide

*Table II in the paper.* Reader's guide in this survey paper for some basic questions with alt-text generation

| **Question** | **Where** |
|:---|:---|
| What exactly is alt-text, and how does it differ from a caption? | Sec. II-A; Fig. 4 |
| Why is asking an LVLM to "describe this image" not enough? | Sec. II-C; F3 |
| Why are charts, tables, and formulas different from photos? | Sec. V; Table VIII |
| What are the main approaches? | Sec. II-E; Fig. 6 |
| What can go wrong, and how do I judge a method? | Sec. VII; Tables XII, XIV |
| Which approach should I use, and what should I read next? | Sec. VIII-D; Table XVIII |

[⬆ Back to menu](#menu)

## Citation

If you find this survey or repository useful, please cite:

```bibtex
@article{pramanik2026alttext,
  title   = {Alt-Text Generation for Documents: A Survey},
  author  = {Pramanik, Subrata and Vishwakarma, Vivek and Maurya, Amritansh and Javed, Mohammed and Doermann, David},
  journal = {IEEE Transactions on Visualization and Computer Graphics},
  note    = {Under review},
  year    = {2026}
}
```

## Menu

- [Reader's Guide](#readers-guide)
- [Survey Methodology](#survey-methodology)
  - [Venues Covered](#venues-covered)
  - [Search Queries and Raw Results](#search-queries-and-raw-results)
- [Background](#background)
  - [Running Example: Caption Is Not Alt Text](#running-example-caption-is-not-alt-text)
  - [Problem Formulation](#problem-formulation)
  - [Development of Generation Paradigms](#development-of-generation-paradigms)
  - [Comparison with Existing Reviews](#comparison-with-existing-reviews)
- [Datasets](#datasets)
- [Element-Level Methods](#element-level-methods)
  - [Each Type of Visual at a Glance](#each-type-of-visual-at-a-glance)
  - [Methods by Visual Type and Paradigm](#methods-by-visual-type-and-paradigm)
- [Document-Level Systems](#document-level-systems)
  - [Representative Systems](#representative-systems)
  - [Deployed AI Tools](#deployed-ai-tools)
- [Evaluation](#evaluation)
  - [Failure Modes](#failure-modes)
  - [Evaluation Measures against the FRUiT Framework](#evaluation-measures-against-the-fruit-framework)
  - [The FRUiT Evaluation Framework](#the-fruit-evaluation-framework)
- [Comparison and Practical Guidance](#comparison-and-practical-guidance)
  - [Qualitative Comparison of Methods](#qualitative-comparison-of-methods)
  - [ChartQA Benchmark](#chartqa-benchmark)
  - [Which Approach Should I Use?](#which-approach-should-i-use)
- [References](#references)
- [Contact](#contact)

## Survey Methodology

We followed PRISMA 2020. OpenAlex was queried in November 2026 with **37 phrases** (each combining a description term with an audience or accessibility term), over the whole index and separately within five core journals, giving **217 OpenAlex query runs** plus **92 DBLP runs** (309 runs in total, all logged). The 32,613 hits yielded 3,017 unique records after deduplication and relevance filtering; **492** were published in the 25 venues, **147** were included after screening, and **79** were added by citation searching, giving **226 studies**.

<p align="center">
<img src="./figures/prisma_flow.png" width="42%">&nbsp;&nbsp;
<img src="./figures/publication_trend.png" width="50%">
</p>

### Venues Covered

*Table VI in the paper.* Venues covered by the search: core venues in accessibility, HCI, and visualization (left) and supporting venues in NLP, vision, and document analysis (right). Cand.: candidate records after automatic filtering; Incl.: studies included from the search. Further studies were added through citation searching.

| **Core venue** | **Cand.** | **Incl.** | **Supporting venue** | **Cand.** | **Incl.** |
|:---|---:|---:|:---|---:|---:|
| ACM ASSETS | 144 | 37 | ACL | 41 | 12 |
| ACM CHI | 98 | 34 | EMNLP | 18 | 7 |
| ACM W4A | 44 | 14 | NAACL | 3 | 1 |
| ACM TACCESS | 29 | 5 | TACL | 1 | 1 |
| UAIS | 17 | 3 | CVPR | 13 | 1 |
| ACM UIST | 10 | 3 | ICCV | 11 | 1 |
| ACM IUI | 8 | 5 | ECCV | 0 | 0 |
| IEEE TVCG | 20 | 12 | NeurIPS | 3 | 1 |
| CGF (EuroVis) | 12 | 10 | ICDAR | 8 | 0 |
| IEEE PacificVis | 2 | 0 | IJDAR | 0 | 0 |
| IEEE CG&A | 3 | 0 | ACM DocEng | 3 | 0 |
| EuroVis short papers | 0 | 0 | JCDL | 4 | 0 |
| IEEE VIS short papers | 0 | 0 |  |  |  |
| **Total (both groups)** | **492** | **147** |  |  |  |

[⬆ Back to menu](#menu)

### Search Queries and Raw Results

Everything needed to check the corpus is in [`data/`](./data):

| **File** | Content |
|:---|:---|
| [`alttext_papers_ALL.xlsx`](./data/alttext_papers_ALL.xlsx) | Complete search record (all sheets below in one workbook) |
| [`all_relevant_492.csv`](./data/all_relevant_492.csv) | The 492 candidates in the 25 venues, with relevance score, visual type, DOI, URL, and the queries that found each one |
| [`other_venues_2525.csv`](./data/other_venues_2525.csv) | The 2,525 records excluded as published outside the 25 venues |
| [`queries_log_309.csv`](./data/queries_log_309.csv) | Every query run (source, query string, number of hits) |
| [`by_venue.csv`](./data/by_venue.csv), [`by_year.csv`](./data/by_year.csv), [`venue_x_year.csv`](./data/venue_x_year.csv), [`by_visual_type.csv`](./data/by_visual_type.csv) | Counts behind Table VI and Fig. 1 of the paper |
| [`alttext_papers_ALL_missing.bib`](./data/alttext_papers_ALL_missing.bib) | BibTeX of the screened candidates |
| [`survey_references.bib`](./data/survey_references.bib) | BibTeX of all references cited in the paper |

[`scripts/rerun_openalex_queries.py`](./scripts/rerun_openalex_queries.py) re-runs every OpenAlex query in the log and reports the hit counts today, so that the search can be checked independently (counts can grow as OpenAlex indexes new records).

[⬆ Back to menu](#menu)

## Background

### Running Example: Caption Is Not Alt Text

<p align="center"><img src="./figures/running_example.png" width="96%"></p>

A **caption** accompanies a visual for every reader; **alt text** *replaces* the visual for a reader who cannot see it; a **long description** is an extended alternative for a complex visual; and an **accessible representation** (data table, navigable structure, sonification, tactile graphic) gives access to the content itself.

### Alt-Text Generation in Four Questions

*Table V in the paper.* Alt-text generation in four questions, linked to the inputs of (1).

| **Question** | Typical answers | Input (1) |
|:---|:---|:---|
| What is the visual? | Photo, chart, table, diagram, formula | *v* |
| What information is available? | Pixels, surrounding text, source data or markup | *v*, *c*, *d* |
| What does the reader need? | Overview, exact values, relations, navigation | *rho* |
| How trustworthy must it be? | Convenience for a social photo; exactness for scientific, medical, or technical content | *rho* |

[⬆ Back to menu](#menu)

### Problem Formulation

<p align="center"><img src="./figures/problem_formulation.png" width="96%"></p>

$$t = f(v, c, d;\, \rho)$$

where *v* is the visual, *c* its document context, *d* any structured source, and *ρ* the reader's needs. A good *t* is judged by the **FRUiT framework** (**F**aithfulness, **R**elevance, **U**sability, **T**rust).

[⬆ Back to menu](#menu)

### Development of Generation Paradigms

<p align="center"><img src="./figures/paradigm_timeline.png" width="96%"></p>

### Qualitative Comparison of Paradigms

*Table XVI in the paper.* Qualitative comparison of generation paradigms, based on the reviewed studies. H: high; M: medium; L: low.

| **Criterion** | P1 | P2 | P3 | P4 | P5 |
|:---|:---|:---|:---|:---|:---|
| Faithfulness to the source | H | L | M | M | H |
| Fluency of the text | L | M | H | H | H |
| Coverage of visual types | L | L | M | H | M |
| Use of document context | L | L | M | H | H |
| Need for task-specific data | L | H | M | L | L |
| Transparency and control | H | L | L | L | H |
| Cost per visual | L | L | L | M | H |

[⬆ Back to menu](#menu)

### Comparison with Existing Reviews

*Table I in the paper.* Comparison with existing reviews. Img.: natural images; Cha.: charts; Tab.: tables; Dia.: diagrams; For.: formulas; Doc.: document-level systems; Gen.: generation methods; BLV: evaluation with BLV readers; LVLM: coverage of large vision–language models. ✓: covered; ○: partly; ✗: not covered.

| **Review** | Year | Img. | Cha. | Tab. | Dia. | For. | Doc. | Gen. | BLV | LVLM |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| Kim *et al.* [\[46\]](https://doi.org/10.1111/cgf.14298) | 2021 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ○ | ✓ | ✗ |
| Hoque *et al.* [\[47\]](https://doi.org/10.1111/cgf.14573) | 2022 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ |
| Hoque and Islam [\[48\]](https://doi.org/10.1111/cgf.15266) | 2024 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ○ | ○ |
| Huang *et al.* [\[49\]](https://arxiv.org/abs/2403.12027) | 2024 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ |
| Wimer *et al.* [\[50\]](https://doi.org/10.1109/tvcg.2024.3356566) | 2024 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Yan *et al.* [\[51\]](https://doi.org/10.1109/access.2025.3571626) | 2025 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ○ | ✓ |
| Hsu *et al.* [\[52\]](https://doi.org/10.1162/tacl.a.653) | 2026 | ✗ | ✓ | ✗ | ○ | ✗ | ✗ | ✓ | ✗ | ✓ |
| Hassan *et al.* [\[53\]](https://doi.org/10.1145/3797867.3829030) | 2026 | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ○ | ✓ | ○ |
| **Ours** | 2026 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

[⬆ Back to menu](#menu)

## Datasets

Representative Datasets

*Table VII in the paper.* Summary of representative datasets for alt-text generation and related description tasks. *Alt-text oriented*: whether the text was written, selected, or validated for readers who cannot see the visual (✓: yes; ○: partly; ✗: no). –: not stated here. [link] directs to paper websites; [code] directs to code websites.

| **Dataset** | Year | Visual type | Source of text | Scale | Alt-text oriented | Links |
|:---|:---|:---|:---|:---|:---|:---|
| ***Natural images and interface elements*** |  |  |  |  |  |  |
| SBU Captions [\[85\]](https://scholar.google.com/scholar?q=%22Im2Text%3A%20Describing%20Images%20Using%201%20Million%20Captioned%20Photographs%22) | 2011 | Photographs | Captions written by photo owners | 1M images | ✗ | [Paper](https://scholar.google.com/scholar?q=%22Im2Text%3A%20Describing%20Images%20Using%201%20Million%20Captioned%20Photographs%22) |
| Flickr30k [\[86\]](https://doi.org/10.1162/tacl_a_00166) | 2014 | Photographs | Crowd-sourced captions | 31K images | ✗ | [Paper](https://doi.org/10.1162/tacl_a_00166) |
| Conceptual Captions [\[87\]](https://doi.org/10.18653/v1/P18-1238) | 2018 | Web images | Filtered and hypernymized HTML Alt-text | 3.3M pairs | ○ | [Paper](https://doi.org/10.18653/v1/P18-1238) · [Code](https://github.com/google-research-datasets/conceptual-captions) |
| VizWiz-Captions [\[88\]](https://doi.org/10.1007/978-3-030-58520-4_25) | 2020 | Photos by blind people | Crowd captions | 39K images | ✓ | [Paper](https://doi.org/10.1007/978-3-030-58520-4_25) |
| VizWiz-VQA-Grounding [\[89\]](https://doi.org/10.1109/CVPR52688.2022.01851) | 2022 | Photos by blind people | Answers grounded in image regions | – | ✓ | [Paper](https://doi.org/10.1109/CVPR52688.2022.01851) |
| Widget Captioning [\[77\]](https://doi.org/10.18653/v1/2020.emnlp-main.443) | 2020 | Interface elements | Crowd-written element descriptions | – | ✓ | [Paper](https://doi.org/10.18653/v1/2020.emnlp-main.443) · [Code](https://github.com/google-research-datasets/widget-caption) |
| Twitter Alt-text [\[90\]](https://arxiv.org/abs/2305.14779) | 2024 | Social media images | User-written Alt-text with post context | – | ✓ | [Paper](https://arxiv.org/abs/2305.14779) |
| ***Charts and scientific figures*** |  |  |  |  |  |  |
| FigureQA [\[91\]](https://arxiv.org/abs/1710.07300) | 2017 | Synthetic charts | Template question–answer pairs | 100K+ figures | ✗ | [Paper](https://arxiv.org/abs/1710.07300) · [Code](https://github.com/Maluuba/FigureQA) |
| Chart2Text [\[76\]](https://doi.org/10.18653/v1/2020.inlg-1.20) | 2020 | Charts | Human-written chart summaries | 8K charts | ✗ | [Paper](https://doi.org/10.18653/v1/2020.inlg-1.20) · [Code](https://github.com/JasonObeid/Chart2Text) |
| SciCap [\[92\]](https://doi.org/10.18653/v1/2021.findings-emnlp.277) | 2021 | Scientific charts | Author-written figure captions | 133K figures | ✗ | [Paper](https://doi.org/10.18653/v1/2021.findings-emnlp.277) · [Code](https://github.com/tingyaohsu/SciCap) |
| Chart-to-Text [\[39\]](https://doi.org/10.18653/v1/2022.acl-long.277) | 2022 | Charts | Human-written chart summaries | 44K charts | ✗ | [Paper](https://doi.org/10.18653/v1/2022.acl-long.277) · [Code](https://github.com/vis-nlp/Chart-to-text) |
| ChartQA [\[93\]](https://doi.org/10.18653/v1/2022.findings-acl.177) | 2022 | Charts | Human-written and generated questions | 9.6K + 23.1K questions | ✗ | [Paper](https://doi.org/10.18653/v1/2022.findings-acl.177) · [Code](https://github.com/vis-nlp/ChartQA) |
| HCI Alt-texts [\[9\]](https://doi.org/10.1145/3517428.3544796) | 2022 | Scientific figures | Author-written Alt-text | – | ✓ | [Paper](https://doi.org/10.1145/3517428.3544796) · [Code](https://github.com/allenai/hci-alt-texts) |
| VisText [\[40\]](https://doi.org/10.18653/v1/2023.acl-long.401) | 2023 | Charts | Crowd captions at levels L1 and L2/L3 | 12K charts | ✓ | [Paper](https://doi.org/10.18653/v1/2023.acl-long.401) · [Code](https://github.com/mitvis/vistext) |
| Alt4Blind [\[83\]](https://doi.org/10.1007/978-3-031-62846-7_35) | 2024 | Charts | Human-written chart Alt-text | 5K charts | ✓ | [Paper](https://doi.org/10.1007/978-3-031-62846-7_35) |
| MMC [\[94\]](https://doi.org/10.18653/v1/2024.naacl-long.70) | 2024 | Charts | Instruction-tuning data for chart understanding | – | ✗ | [Paper](https://doi.org/10.18653/v1/2024.naacl-long.70) · [Code](https://github.com/FuxiaoLiu/MMC) |
| SciFIBench [\[95\]](https://doi.org/10.52202/079017-0593) | 2024 | Scientific figures | Figure–caption matching questions | – | ✗ | [Paper](https://doi.org/10.52202/079017-0593) · [Code](https://github.com/jonathan-roberts1/SciFIBench) |
| ***Tables, diagrams, and documents*** |  |  |  |  |  |  |
| WikiTableQuestions [\[96\]](https://doi.org/10.3115/v1/P15-1142) | 2015 | Tables | Crowd-written questions | 22K questions | ✗ | [Paper](https://doi.org/10.3115/v1/P15-1142) · [Code](https://github.com/ppasupat/WikiTableQuestions) |
| TabFact [\[97\]](https://arxiv.org/abs/1909.02164) | 2020 | Tables | Crowd-written statements | 16K tables | ✗ | [Paper](https://arxiv.org/abs/1909.02164) · [Code](https://github.com/wenhuchen/Table-Fact-Checking) |
| ToTTo [\[41\]](https://doi.org/10.18653/v1/2020.emnlp-main.89) | 2020 | Tables | Revised sentences for highlighted cells | 120K+ examples | ✗ | [Paper](https://doi.org/10.18653/v1/2020.emnlp-main.89) · [Code](https://github.com/google-research-datasets/ToTTo) |
| PubTabNet [\[98\]](https://arxiv.org/abs/1911.10683) | 2020 | Table images | Table structure from publication markup | 568K images | ✗ | [Paper](https://arxiv.org/abs/1911.10683) · [Code](https://github.com/ibm-aur-nlp/PubTabNet) |
| AI2D [\[42\]](https://arxiv.org/abs/1603.07396) | 2016 | Diagrams | Diagram parse graphs and questions | 5K diagrams | ✗ | [Paper](https://arxiv.org/abs/1603.07396) |
| AI2D-RST [\[99\]](https://doi.org/10.1007/s10579-020-09517-1) | 2021 | Diagrams | Multilayer structural annotations | 1K diagrams | ✗ | [Paper](https://doi.org/10.1007/s10579-020-09517-1) · [Code](https://github.com/thiippal/AI2D-RST) |
| Directed graphs [\[100\]](https://doi.org/10.1007/978-3-032-38407-2_59) | 2026 | Graphs | Benchmark with BLV evaluation | 60 graphs | ✓ | [Paper](https://doi.org/10.1007/978-3-032-38407-2_59) |
| PDF accessibility [\[35\]](https://arxiv.org/abs/2509.18965) | 2025 | Scholarly PDFs | Annotated accessibility criteria, including Alt-text | – | ✓ | [Paper](https://arxiv.org/abs/2509.18965) |

[⬆ Back to menu](#menu)

## Element-Level Methods

### Each Type of Visual at a Glance

*Table VIII in the paper.* Each type of visual at a glance. The template is the same for every row; the subsections give the evidence. *v→d*: structure recovered from the visual and then used for generation.

| **Visual** | Problem: what must survive | Main approaches | What works | What remains unsolved |
|:---|:---|:---|:---|:---|
| Natural images and icons | Objects, people, and actions that matter here; for icons, the purpose | Templates of detected concepts; captioning models; LVLMs with page or post context; co-authoring | Conditioning on context [\[90\]](https://arxiv.org/abs/2305.14779)[\[73\]](https://doi.org/10.1145/3663548.3675658); reader-selected detail [\[104\]](https://doi.org/10.1109/ACCESS.2025.3577519) | Choosing what is relevant; describing people fairly [\[105\]](https://doi.org/10.18653/2026.findings-emnlp.12); unverifiable errors [\[36\]](https://doi.org/10.1145/3663547.3746393) |
| **Charts** | Exact values, trends, and encodings | Pixels *→* table *→* text; direct LVLM description; generation from given data; conversational access | Grounding in the data table [\[76\]](https://doi.org/10.18653/v1/2020.inlg-1.20)[\[106\]](https://arxiv.org/abs/2212.10505); enforcing levels L1–L3 [\[40\]](https://doi.org/10.18653/v1/2023.acl-long.401) | Numerical hallucination [\[34\]](https://doi.org/10.18653/v1/2024.findings-acl.41)[\[33\]](https://doi.org/10.1109/iccv51701.2025.01224); use of context; right level of detail; verification by the reader |
| **Tables** | Cells, headers, and the relations between them | Real table markup; text for highlighted cells; table recognition, then summary and navigation | Keeping the structure [\[13\]](https://www.w3.org/TR/WCAG21/#info-and-relationships); summary plus cell navigation [\[81\]](https://doi.org/10.1145/3706598.3714329); logical forms [\[107\]](https://scholar.google.com/scholar?q=%22Automatic%20Logical%20Forms%20Improve%20Fidelity%20in%20Table-to-Text%20Generation%22) | Image tables; choosing cells to describe; no alt-text dataset for tables |
| **Diagrams** | Nodes, edges, direction, and order | Parse graphs; arrow-aware LVLMs; graph representations; touch and audio exploration | Making topology explicit [\[42\]](https://arxiv.org/abs/1603.07396)[\[108\]](https://arxiv.org/abs/2505.07864)[\[109\]](https://arxiv.org/abs/2507.22938) | Descriptions that preserve topology; no fine-tuned (P3) method; BLV evaluation has only begun [\[100\]](https://doi.org/10.1007/978-3-032-38407-2_59) |
| **Formulas** | Every symbol, script, and nesting level | Source markup (LaTeX, MathML) to speech; image *→* LaTeX transcription; human correction | Preserving source structure [\[110\]](https://doi.org/10.1145/3234695.3241029)[\[57\]](https://www.w3.org/Math/); user-confirmed structure [\[70\]](https://arxiv.org/abs/2503.22216) | Image-only formulas; language-dependent verbalization [\[111\]](https://scholar.google.com/scholar?q=%22Chinese%20Spelling%20Text%20Generation%20of%20Mathematical%20Formulas%22); no P3 or P4 method in our selection |

[⬆ Back to menu](#menu)

### Methods by Visual Type and Paradigm

*Table IX in the paper.* Representative methods mapped onto type of visual and generation paradigm (Section II-E). A method appears in more than one cell when it combines paradigms; for diagrams, closely related understanding tasks are included because they provide components for description. –: no representative study in our selection.

| Type of visual | P1: Rule / template / retrieval | P2: Task-specific neural | P3: Fine-tuned pretrained | P4: Large (vision–)language models | P5: Human–AI co-authoring |
|:---|:---|:---|:---|:---|:---|
| Natural images and icons | ESP Game [\[74\]](https://doi.org/10.1145/985692.985733); WebInSight [\[17\]](https://doi.org/10.1145/1168987.1169018); Automatic Alt-text [\[19\]](https://doi.org/10.1145/2998181.2998364); Caption Crawler [\[18\]](https://doi.org/10.1145/3173574.3174092) | Show and Tell [\[20\]](https://scholar.google.com/scholar?q=%22Show%20and%20Tell%3A%20A%20Neural%20Image%20Caption%20Generator%22); Bottom-up attention [\[21\]](https://scholar.google.com/scholar?q=%22Bottom-Up%20and%20Top-Down%20Attention%20for%20Image%20Captioning%20and%20Visual%20Question%20Answering%22); Unblind Your Apps [\[112\]](https://doi.org/10.1145/3377811.3380327); Widget Captioning [\[77\]](https://doi.org/10.18653/v1/2020.emnlp-main.443) | Oscar [\[78\]](https://scholar.google.com/scholar?q=%22Oscar%3A%20Object-Semantics%20Aligned%20Pre-Training%20for%20Vision-Language%20Tasks%22); BLIP [\[23\]](https://arxiv.org/abs/2201.12086); Context-aware Alt-text [\[90\]](https://arxiv.org/abs/2305.14779); MCM-DPO [\[113\]](https://doi.org/10.1145/3746027.3754805) | Context-aware descriptions [\[73\]](https://doi.org/10.1145/3663548.3675658); AlternAtIve [\[104\]](https://doi.org/10.1109/ACCESS.2025.3577519); Caption [\[114\]](https://doi.org/10.1145/3746058.3758413); Sticker interpreter [\[115\]](https://doi.org/10.1145/3797867.3829003) | Twitter A11y [\[6\]](https://doi.org/10.1145/3313831.3376728); Ga11y [\[116\]](https://doi.org/10.1145/3491102.3502092); AltAuthor [\[117\]](https://doi.org/10.1145/3708557.3716366); Altify [\[118\]](https://doi.org/10.1145/3800424.3800427) |
| Charts and visualizations | SIGHT [\[75\]](https://doi.org/10.1145/1805986.1806009); Chart-Text [\[119\]](https://arxiv.org/abs/1812.10636); Alt-Texify [\[120\]](https://doi.org/10.5220/0010994600003176); AltGosling [\[121\]](https://doi.org/10.1093/bioinformatics/btae670) | Chart2Text [\[76\]](https://doi.org/10.18653/v1/2020.inlg-1.20); SciCap [\[92\]](https://doi.org/10.18653/v1/2021.findings-emnlp.277); Visualization recognition [\[122\]](https://doi.org/10.1111/cgf.13686) | Chart-to-Text [\[39\]](https://doi.org/10.18653/v1/2022.acl-long.277); VisText [\[40\]](https://doi.org/10.18653/v1/2023.acl-long.401); MatCha [\[123\]](https://doi.org/10.18653/v1/2023.acl-long.714); AltChart [\[79\]](https://scholar.google.com/scholar?q=%22AltChart%3A%20Enhancing%20VLM-Based%20Chart%20Summarization%20Through%20Multi-Pretext%20Tasks%22) | DePlot [\[106\]](https://arxiv.org/abs/2212.10505); ChartInstruct [\[103\]](https://doi.org/10.18653/v1/2024.findings-acl.619); ChartGemma [\[80\]](https://arxiv.org/abs/2407.04172); ChartCap [\[33\]](https://doi.org/10.1109/iccv51701.2025.01224); VizAbility [\[124\]](https://doi.org/10.1145/3654777.3676414) | Alt4Blind [\[83\]](https://doi.org/10.1007/978-3-031-62846-7_35); FigurA11y [\[28\]](https://doi.org/10.1145/3640543.3645212); MatplotAlt [\[125\]](https://doi.org/10.1111/cgf.70119) |
| **Tables** | EnTable [\[126\]](https://doi.org/10.1145/2700648.2811344); Table transcoding [\[127\]](https://doi.org/10.1145/3342282) | Structure-aware seq2seq [\[128\]](https://scholar.google.com/scholar?q=%22Table-to-Text%20Generation%20by%20Structure-Aware%20seq2seq%20Learning%22) | ToTTo [\[41\]](https://doi.org/10.18653/v1/2020.emnlp-main.89); SciGen [\[129\]](https://scholar.google.com/scholar?q=%22SciGen%3A%20A%20Dataset%20for%20Reasoning-Aware%20Text%20Generation%20from%20Scientific%20Tables%22); Logical forms [\[107\]](https://scholar.google.com/scholar?q=%22Automatic%20Logical%20Forms%20Improve%20Fidelity%20in%20Table-to-Text%20Generation%22) | LLM table-to-text [\[130\]](https://scholar.google.com/scholar?q=%22Investigating%20Table-to-Text%20Generation%20Capabilities%20of%20Large%20Language%20Models%20in%20Real-World%20Information%20Seeking%20Scenarios%22); TableNarrator [\[81\]](https://doi.org/10.1145/3706598.3714329) | TableNarrator [\[81\]](https://doi.org/10.1145/3706598.3714329) |
| Diagrams and scientific figures | Diagram summarization [\[131\]](https://scholar.google.com/scholar?q=%22Summarization%20of%20Diagrams%20in%20Documents%22); Chemical diagrams [\[132\]](https://doi.org/10.1145/2745555.2746667) | AI2D [\[42\]](https://arxiv.org/abs/1603.07396); Block diagram-to-text [\[133\]](https://scholar.google.com/scholar?q=%22Block%20Diagram-to-Text%3A%20Understanding%20Block%20Diagram%20Images%20by%20Generating%20Natural%20Language%20Descriptors%22) | – | Arrow-guided VLM [\[108\]](https://arxiv.org/abs/2505.07864); Follow the Flow [\[134\]](https://scholar.google.com/scholar?q=%22Follow%20the%20Flow%3A%20Fine-Grained%20Flowchart%20Attribution%20with%20Neurosymbolic%20Agents%22); Zeno [\[135\]](https://doi.org/10.1145/3797867.3841231) | AutoChemplete [\[136\]](https://doi.org/10.1145/3587281.3587293); SciCapenter [\[137\]](https://doi.org/10.1145/3613905.3650738) |
| Mathematical formulas | Axessibility [\[110\]](https://doi.org/10.1145/3234695.3241029); ALAP [\[138\]](https://doi.org/10.1145/3290605.3300734) | Formula verbalization [\[111\]](https://scholar.google.com/scholar?q=%22Chinese%20Spelling%20Text%20Generation%20of%20Mathematical%20Formulas%22); Formula transcription [\[139\]](https://scholar.google.com/scholar?q=%22Investigating%20Models%20for%20the%20Transcription%20of%20Mathematical%20Formulas%20in%20Images%22) | – | – | PAVE 2.0 [\[70\]](https://arxiv.org/abs/2503.22216) |

[⬆ Back to menu](#menu)

## Document-Level Systems

<p align="center"><img src="./figures/document_lifecycle.png" width="96%"></p>

### Representative Systems

*Table X in the paper.* Representative systems that integrate alt-text generation into documents and platforms. *Paradigm*: P1 rule, template, or retrieval; P2 task-specific neural; P3 fine-tuned pretrained; P4 large (vision–)language model; P5 human–AI co-authoring. *Inputs* (see (1)): *v* visual; *c* document context; *d* structured source; *v→d* structure recovered from the visual. [link] directs to paper websites; [code] directs to code websites.

| **System** | Year | Stage | Setting | Visual types | Paradigm | Inputs | Links |
|:---|:---|:---|:---|:---|:---|:---|:---|
| FigurA11y [\[28\]](https://doi.org/10.1145/3640543.3645212) | 2024 | Authoring | Scientific papers | Scientific figures | P4, P5 | *v*+*c* | [Paper](https://doi.org/10.1145/3640543.3645212) · [Code](https://github.com/allenai/figura11y) |
| Alt4Blind [\[83\]](https://doi.org/10.1007/978-3-031-62846-7_35) | 2024 | Authoring | Charts | Charts | P5 | *v* | [Paper](https://doi.org/10.1007/978-3-031-62846-7_35) |
| MatplotAlt [\[125\]](https://doi.org/10.1111/cgf.70119) | 2025 | Authoring | Computational notebooks | Charts | P1, P4 | *v*+*d* | [Paper](https://doi.org/10.1111/cgf.70119) · [Code](https://github.com/make4all/matplotalt) |
| AltAuthor [\[117\]](https://doi.org/10.1145/3708557.3716366) | 2025 | Authoring | Web pages | Images | P4, P5 | *v*+*c* | [Paper](https://doi.org/10.1145/3708557.3716366) |
| Altify [\[118\]](https://doi.org/10.1145/3800424.3800427) | 2026 | Authoring | Mobile apps | Icons | P4, P5 | *v*+*c* | [Paper](https://doi.org/10.1145/3800424.3800427) |
| SciA11y [\[205\]](https://doi.org/10.1145/3441852.3476545) | 2021 | Remediation | Scientific PDFs | Whole paper | P2 | *v* | [Paper](https://doi.org/10.1145/3441852.3476545) |
| PAVE 2.0 [\[70\]](https://arxiv.org/abs/2503.22216) | 2025 | Remediation | Scientific PDFs | Formulas, document tags | P5 | *v→d* | [Paper](https://arxiv.org/abs/2503.22216) |
| AltGen [\[207\]](https://doi.org/10.1145/3730436.3730449) | 2025 | Remediation | EPUB books | Images | P4 | *v* | [Paper](https://doi.org/10.1145/3730436.3730449) |
| Baglodi *et al.* [\[29\]](https://doi.org/10.1145/3663547.3759748) | 2025 | Remediation | Educational documents | Images and figures | P4 | *v*+*c* | [Paper](https://doi.org/10.1145/3663547.3759748) |
| AccessGuru [\[210\]](https://doi.org/10.1145/3663547.3746360) | 2025 | Remediation | Web pages (HTML) | All accessibility violations | P4 | HTML | [Paper](https://doi.org/10.1145/3663547.3746360) |
| Lecture visuals [\[30\]](https://doi.org/10.1145/3797867.3829048) | 2026 | Remediation | Lecture slides | Slide visuals | P4 | *v*+*c* | [Paper](https://doi.org/10.1145/3797867.3829048) |
| Twitter A11y [\[6\]](https://doi.org/10.1145/3313831.3376728) | 2020 | Reading | Social media | Images | P1, P2, P5 | *v*+*c* | [Paper](https://doi.org/10.1145/3313831.3376728) |
| ImageExplorer [\[37\]](https://doi.org/10.1145/3491102.3501966) | 2022 | Reading | Mobile images | Images | P2 | *v* | [Paper](https://doi.org/10.1145/3491102.3501966) |
| AlternAtIve [\[104\]](https://doi.org/10.1109/ACCESS.2025.3577519) | 2025 | Reading | Web pages | Images, STEM images | P4 | *v* | [Paper](https://doi.org/10.1109/ACCESS.2025.3577519) |
| TableNarrator [\[81\]](https://doi.org/10.1145/3706598.3714329) | 2025 | Reading | Image tables | Tables | P4 | *v→d* | [Paper](https://doi.org/10.1145/3706598.3714329) |
| GeoVisA11y [\[163\]](https://doi.org/10.1145/3772318.3790334) | 2026 | Reading | Geovisualizations | Maps | P4 | *v*+*d* | [Paper](https://doi.org/10.1145/3772318.3790334) |

[⬆ Back to menu](#menu)

### Deployed AI Tools

*Table XI in the paper.* Deployed AI tools that describe visuals for BLV readers, by stage of the document life cycle, according to their official documentation (accessed November 2026). Q&A: the reader can ask follow-up questions.

| **Tool** | Stage | What it produces | Q&A |
|:---|:---|:---|:---|
| Word, PowerPoint [\[214\]](https://techcommunity.microsoft.com/blog/Microsoft365InsiderBlog/richer-alt-text-in-word-and-powerpoint-powered-by-generative-ai/4466593)[\[216\]](https://support.microsoft.com/en-us/accessibility/copilot/frequently-asked-questions-about-ai-generated-alt-text) | Authoring | Draft Alt-text for the author to edit | ✗ |
| Acrobat auto-tag [\[217\]](https://developer.adobe.com/document-services/docs/overview/pdf-accessibility-auto-tag-api/) | Remediation | Tags and reading order; no Alt-text | ✗ |
| Facebook automatic Alt-text [\[19\]](https://doi.org/10.1145/2998181.2998364) | Reading | List of detected concepts | ✗ |
| VoiceOver [\[218\]](https://support.apple.com/111799) | Reading | Image description | ✗ |
| Lookout, TalkBack [\[219\]](https://blog.google/outreach-initiatives/accessibility/global-accessibility-awareness-day-google-product-update/)[\[220\]](https://www.android.com/accessibility/vision/) | Reading | Image description | ✓ |
| Seeing AI [\[221\]](https://blogs.microsoft.com/accessibility/seeing-ai-app-launches-on-android-including-new-and-updated-features-and-new-languages/) | Reading | Photo description; document chat | ✓ |
| Be My AI [\[222\]](https://www.bemyeyes.com/?p=6455) | Reading | Detailed description | ✓ |

[⬆ Back to menu](#menu)

## Evaluation

### Failure Modes

*Table XII in the paper.* Failure modes of generated alt-text. Examples refer to the running example of Fig. 4 unless stated otherwise.

| **Dimension** | **Failure** | **Example** | **Most affected** | **Why dangerous** |
|:---|:---|:---|:---|:---|
| **Faithfulness** | Hallucinated content | Mentions a second series or a legend that is not there | Photos, figures | Misinformation |
| **Faithfulness** | Wrong value | "13,000 in August" instead of 31,000 | Charts, tables | Silent factual error |
| **Faithfulness** | Wrong relation | Describes A*→*B as B*→*A (flowchart) | Diagrams | Reverses the meaning |
| **Faithfulness** | Wrong structure | Reads *x^2_i* as *x_2^i* (formula) | Formulas, tables | Changes the content |
| **Relevance** | Context omission | Accurate, but ignores the campaign named in the text | All | Misses why the visual is there |
| **Usability** | Overdescription | Reads every tick label and grid line | Complex figures | Slow, unusable |
| **Usability** | Underdescription | "A chart showing results." | Charts | No equivalent information |
| **Trust** | Unsupported interpretation | "Visitors will keep rising next year." | Charts, scientific figures | Misleading inference |

[⬆ Back to menu](#menu)

### Evaluation Measures against the FRUiT Framework

*Table XIII in the paper.* Evaluation methods assessed against the four dimensions of the FRUiT framework (Section VII-E). ✓: measured directly; ○: partly or indirectly; ✗: not measured. [link]/[code]: paper/code website.

| Method family | Ref. | Faithful | Relevant | Usable | Trust | Links |
|:---|:---|:---|:---|:---|:---|:---|
| Lexical (BLEU, CIDEr) [\[225\]](https://doi.org/10.3115/1073083.1073135)[\[228\]](https://scholar.google.com/scholar?q=%22CIDEr%3A%20Consensus-Based%20Image%20Description%20Evaluation%22) | Yes | ○ | ✗ | ✗ | ✗ | [Paper](https://doi.org/10.3115/1073083.1073135) · [Code](https://github.com/salaniz/pycocoevalcap) |
| Embedding (BERTScore) [\[230\]](https://arxiv.org/abs/1904.09675) | Yes | ○ | ✗ | ✗ | ✗ | [Paper](https://arxiv.org/abs/1904.09675) · [Code](https://github.com/Tiiiger/bert_score) |
| Reference-free (CLIPScore) [\[231\]](https://doi.org/10.18653/v1/2021.emnlp-main.595)[\[232\]](https://doi.org/10.18653/v1/2024.emnlp-main.1125) | No | ○ | ✗ | ✗ | ✗ | [Paper](https://doi.org/10.18653/v1/2021.emnlp-main.595) · [Code](https://github.com/jmhessel/clipscore) |
| Source-grounded (PARENT) [\[170\]](https://doi.org/10.18653/v1/P19-1483)[\[159\]](https://doi.org/10.18653/v1/2024.acl-long.472) | Source | ✓ | ✗ | ✗ | ○ | [Paper](https://doi.org/10.18653/v1/P19-1483) · [Code](https://github.com/google-research/language/tree/master/language/table_text_eval) |
| Rule-based checkers [\[233\]](https://doi.org/10.1145/1216295.1216364)[\[234\]](https://doi.org/10.1145/3315002.3317558) | No | ✗ | ✗ | ○ | ✗ | [Paper](https://doi.org/10.1145/1216295.1216364) |
| LLM-based judges [\[102\]](https://doi.org/10.18653/v1/2023.findings-emnlp.363)[\[236\]](https://doi.org/10.1145/3811427.3811431)[\[35\]](https://arxiv.org/abs/2509.18965) | Optional | ○ | ○ | ○ | ○ | [Paper](https://doi.org/10.18653/v1/2023.findings-emnlp.363) |
| Sighted human rating | Optional | ✓ | ○ | ○ | ○ | – |
| BLV user study [\[11\]](https://doi.org/10.1109/TVCG.2021.3114770)[\[16\]](https://doi.org/10.18653/v1/2022.emnlp-main.309)[\[7\]](https://doi.org/10.1145/3797867.3841219) | No | ○ | ✓ | ✓ | ○ | [Paper](https://doi.org/10.1109/TVCG.2021.3114770) |

[⬆ Back to menu](#menu)

### The FRUiT Evaluation Framework

*Table XIV in the paper.* The FRUiT framework (Faithfulness, Relevance, Usability, Trust): what to measure and the minimum to report per dimension.

| **Dimension** | What to measure | Minimum to report |
|:---|:---|:---|
| **F**aithfulness | Consistency with *v* and *d*; numerical accuracy; relation and topology correctness; hallucination rate [\[170\]](https://doi.org/10.18653/v1/P19-1483)[\[159\]](https://doi.org/10.18653/v1/2024.acl-long.472) | Statement-level error rate against *d* or a human check, by failure mode (Table XII) |
| **R**elevance | Consistency with *c*; coverage of the visual's purpose; redundancy with the surrounding text [\[16\]](https://doi.org/10.18653/v1/2022.emnlp-main.309) | Ratings collected with the context shown to the raters |
| **U**sability | Task completion; time to answer; preference and usefulness; cognitive load [\[11\]](https://doi.org/10.1109/TVCG.2021.3114770)[\[81\]](https://doi.org/10.1145/3706598.3714329) | A task-based study, with BLV participants where feasible |
| **T**rust | Rate of unsupported claims; calibration of stated uncertainty; traceability of each statement to evidence [\[19\]](https://doi.org/10.1145/2998181.2998364)[\[36\]](https://doi.org/10.1145/3663547.3746393) | Share of statements linked to evidence in *v*, *c*, or *d* |

*Always state:* visual types; whether *c* and *d* were given; text length; and whether references are captions or alt-text [\[38\]](https://doi.org/10.18653/v1/2024.nlp4pi-1.26).

[⬆ Back to menu](#menu)

## Comparison and Practical Guidance

### Qualitative Comparison of Methods

*Table XV in the paper.* Comparison of representative methods. *Inputs* (see (1)): *v* visual; *c* document context; *d* given structured source; *v→d* structure recovered from the visual and then used for generation. [link] directs to paper websites; [code] directs to code websites.

| **Method** | Visual | Paradigm | Inputs | Output | Main strength | Main limitation | Links |
|:---|:---|:---|:---|:---|:---|:---|:---|
| Automatic alt-text [\[19\]](https://doi.org/10.1145/2998181.2998364) | Photos | P1 | *v* | Template of detected concepts | Deployed at scale; signals uncertainty | No relations between concepts; ignores context | [Paper](https://doi.org/10.1145/2998181.2998364) |
| BLIP [\[23\]](https://arxiv.org/abs/2201.12086) | Photos | P3 | *v* | Caption | Learns from noisy web data by filtering its captions | Describes the image without its context | [Paper](https://arxiv.org/abs/2201.12086) · [Code](https://github.com/salesforce/BLIP) |
| Srivatsan *et al.* [\[90\]](https://arxiv.org/abs/2305.14779) | Photos | P3 | *v*+*c* | alt-text | Conditions on the text of the post | Evaluated on one platform | [Paper](https://arxiv.org/abs/2305.14779) |
| Context-aware descriptions [\[73\]](https://doi.org/10.1145/3663548.3675658) | Web images | P4 | *v*+*c* | alt-text | Uses page context; preferred by BLV users | Context must first be extracted from the page | [Paper](https://doi.org/10.1145/3663548.3675658) |
| SIGHT [\[75\]](https://doi.org/10.1145/1805986.1806009) | Bar and line charts | P1 | *v→d* | Message summary | Conveys the intended message | Few chart types | [Paper](https://doi.org/10.1145/1805986.1806009) |
| VisText [\[40\]](https://doi.org/10.18653/v1/2023.acl-long.401) | Charts | P3 | *v*, *d* | L1 and L2/L3 captions | Separates construction from statistics and trends | Limited chart types | [Paper](https://doi.org/10.18653/v1/2023.acl-long.401) · [Code](https://github.com/mitvis/vistext) |
| DePlot [\[106\]](https://arxiv.org/abs/2212.10505) | Charts | P4 | *v→d* | Table, then LLM output | Reasoning over a recovered table | De-rendering errors propagate | [Paper](https://arxiv.org/abs/2212.10505) · [Code](https://github.com/google-research/google-research/tree/master/deplot) |
| FigurA11y [\[28\]](https://doi.org/10.1145/3640543.3645212) | Scientific figures | P4, P5 | *v*+*c* | Draft and suggestions | Uses the text of the paper | Requires author effort | [Paper](https://doi.org/10.1145/3640543.3645212) · [Code](https://github.com/allenai/figura11y) |
| Umwelt [\[185\]](https://doi.org/10.1145/3613904.3641996) | Charts | P1 | *d* | Text, sound, and visual views | Coequal multimodal representations | Needs the data specification | [Paper](https://doi.org/10.1145/3613904.3641996) · [Code](https://github.com/mitvis/umwelt) |
| ToTTo [\[41\]](https://doi.org/10.18653/v1/2020.emnlp-main.89) | Tables | P3 | *d* | Sentence on highlighted cells | Controlled, faithful generation | Needs a structured table and a cell selection | [Paper](https://doi.org/10.18653/v1/2020.emnlp-main.89) · [Code](https://github.com/google-research-datasets/ToTTo) |
| TableNarrator [\[81\]](https://doi.org/10.1145/3706598.3714329) | Table images | P4 | *v→d* | Summary and navigation | Overview plus access to values | Depends on table recognition | [Paper](https://doi.org/10.1145/3706598.3714329) |
| Arrow-guided VLM [\[108\]](https://arxiv.org/abs/2505.07864) | Flowcharts | P4 | *v* | Answers about the flowchart | Encodes arrow direction explicitly | Targets understanding, not description | [Paper](https://arxiv.org/abs/2505.07864) |
| PAVE 2.0 [\[70\]](https://arxiv.org/abs/2503.22216) | Formulas | P5 | *v→d* | Structured formula alternative | Exact structure confirmed by the user | Requires manual correction | [Paper](https://arxiv.org/abs/2503.22216) |

[⬆ Back to menu](#menu)

### ChartQA Benchmark

*Table XVII in the paper.* ChartQA relaxed accuracy (\%) as reported by Masry *et al.* [\[80\]](https://arxiv.org/abs/2407.04172). Aug.: automatically generated questions; Human: human-written questions; –: not reported. [link] directs to paper websites; [code] directs to code websites.

| **Model** | Aug. | Human | Average | Links |
|:---|:---|:---|:---|:---|
| Pix2Struct [\[241\]](https://arxiv.org/abs/2210.03347) | 81.6 | 30.5 | 56.0 | [Paper](https://arxiv.org/abs/2210.03347) · [Code](https://github.com/google-research/pix2struct) |
| MatCha [\[123\]](https://doi.org/10.18653/v1/2023.acl-long.714) | 90.2 | 38.2 | 64.2 | [Paper](https://doi.org/10.18653/v1/2023.acl-long.714) · [Code](https://github.com/google-research/google-research/tree/master/deplot) |
| UniChart [\[157\]](https://doi.org/10.18653/v1/2023.emnlp-main.906) | 88.56 | 43.92 | 66.24 | [Paper](https://doi.org/10.18653/v1/2023.emnlp-main.906) · [Code](https://github.com/vis-nlp/UniChart) |
| ChartLlama [\[242\]](https://arxiv.org/abs/2311.16483) | 90.36 | 48.96 | 69.66 | [Paper](https://arxiv.org/abs/2311.16483) · [Code](https://github.com/tingxueronghua/ChartLlama-code) |
| ChartAssistant [\[243\]](https://doi.org/10.18653/v1/2024.findings-acl.463) | 93.90 | 65.90 | 79.90 | [Paper](https://doi.org/10.18653/v1/2024.findings-acl.463) · [Code](https://github.com/OpenGVLab/ChartAst) |
| ChartGemma [\[80\]](https://arxiv.org/abs/2407.04172) | 90.80 | 69.52 | 80.16 | [Paper](https://arxiv.org/abs/2407.04172) · [Code](https://github.com/vis-nlp/ChartGemma) |
| Gemini Pro [\[26\]](https://arxiv.org/abs/2312.11805) | – | – | 74.1 | [Paper](https://arxiv.org/abs/2312.11805) |
| GPT-4V [\[25\]](https://arxiv.org/abs/2309.17421) | – | – | 78.5 | [Paper](https://arxiv.org/abs/2309.17421) |

[⬆ Back to menu](#menu)

### Which Approach Should I Use?

*Table XVIII in the paper.* Which approach should I use? Starting points by situation, derived from the reviewed evidence (Sections V–VII). *v→d*: recover the structure from the visual, then generate from it.

| Your situation | Best starting point | Avoid relying on | Key evaluation | Read first |
|:---|:---|:---|:---|:---|
| Natural photograph | LVLM with document context (*v*+*c*) | Generic caption | Relevance with context shown; BLV usefulness | [\[16\]](https://doi.org/10.18653/v1/2022.emnlp-main.309)[\[73\]](https://doi.org/10.1145/3663548.3675658)[\[90\]](https://arxiv.org/abs/2305.14779) |
| Icon or interface element | Purpose inferred from the app or page | Appearance only | Task completion | [\[77\]](https://doi.org/10.18653/v1/2020.emnlp-main.443)[\[114\]](https://doi.org/10.1145/3746058.3758413)[\[118\]](https://doi.org/10.1145/3800424.3800427) |
| Chart with source data | Generation from *d*, organized by levels L1–L3 | Pixels alone | Value accuracy against *d* | [\[40\]](https://doi.org/10.18653/v1/2023.acl-long.401)[\[125\]](https://doi.org/10.1111/cgf.70119)[\[185\]](https://doi.org/10.1145/3613904.3641996) |
| Raster chart without data | Recover the table, then generate (*v→d*) | Fluent direct caption | Extraction accuracy and factual consistency | [\[106\]](https://arxiv.org/abs/2212.10505)[\[34\]](https://doi.org/10.18653/v1/2024.findings-acl.41)[\[159\]](https://doi.org/10.18653/v1/2024.acl-long.472) |
| **Table** | Keep or recover the structure; summary plus navigation | Prose-only description | Navigation tasks; faithfulness of the summary | [\[13\]](https://www.w3.org/TR/WCAG21/#info-and-relationships)[\[41\]](https://doi.org/10.18653/v1/2020.emnlp-main.89)[\[81\]](https://doi.org/10.1145/3706598.3714329) |
| Flowchart or diagram | Graph or topology representation | Unconstrained LVLM prose | Correctness of edges, direction, and order | [\[42\]](https://arxiv.org/abs/1603.07396)[\[108\]](https://arxiv.org/abs/2505.07864)[\[100\]](https://doi.org/10.1007/978-3-032-38407-2_59) |
| **Formula** | LaTeX or MathML source; transcribe and confirm if image only | Paraphrase alone | Exact structural match | [\[57\]](https://www.w3.org/Math/)[\[110\]](https://doi.org/10.1145/3234695.3241029)[\[70\]](https://arxiv.org/abs/2503.22216) |
| High-stakes document (scientific, medical, legal) | Any row above, plus review by the author (P5) | Unreviewed output | Statement-level verification | [\[82\]](https://doi.org/10.1145/3441852.3471207)[\[28\]](https://doi.org/10.1145/3640543.3645212)[\[83\]](https://doi.org/10.1007/978-3-031-62846-7_35) |

[⬆ Back to menu](#menu)

### Open Challenges and Research Directions

*Table XIX in the paper.* Open challenges (C1–C8) and the research directions (D1–D7) that address them.

| **Challenge** | Direction |
|:---|:---|
| C1 Hallucination and faithfulness | D1 Source-grounded, verifiable generation |
| C2 Context and personalization | D2 Context-aware, layered descriptions |
| C3 Structurally complex visuals | D3 Structure-first methods |
| C4 Document-level integration | D4 End-to-end document pipelines |
| C5 Training data for sighted readers | D5 BLV-centered benchmarks and metrics |
| C6 Reader-centered evaluation | D5 BLV-centered benchmarks and metrics |
| C7 Languages and specialized domains | D7 Multilingual and domain models |
| C8 Trust, transparency, and provenance | D1, D6 Verification and co-authoring |

[⬆ Back to menu](#menu)

## References

All 246 references cited in the paper, numbered as in the paper. Each title links to the paper (DOI, publisher, or arXiv page).

1. [Web Content Accessibility Guidelines (WCAG) 2.1](https://www.w3.org/TR/WCAG21/). Andrew Kirkpatrick et al., 2018.
2. [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/). World Wide Web Consortium (W3C), 2023.
3. [World Report on Vision](https://iris.who.int/handle/10665/328717). World Health Organization, 2019.
4. [The WebAIM Million: An Accessibility Analysis of the Top 1,000,000 Home Pages](https://webaim.org/projects/million/). WebAIM, 2026.
5. [`It's Almost Like They're Trying to Hide It': How User-Provided Image Descriptions Have Failed to Make Twitter Accessible](https://doi.org/10.1145/3308558.3313605). Gleason, Cole et al., Proc. Web Conf. (WWW), 2019.
6. [Twitter A11y: A Browser Extension to Make Twitter Images Accessible](https://doi.org/10.1145/3313831.3376728). Gleason, Cole et al., Proc. CHI Conf. Human Factors Comput. Syst, 2020.
7. [Evaluating the Quality of LLM Alt-Text for Wikipedia: Insights from Editors, Blind and Low-Vision Users, and Crowdworkers](https://doi.org/10.1145/3797867.3841219). Wei, Tracy et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
8. [Uncovering the New Accessibility Crisis in Scholarly PDFs: Publishing Model and Platform Changes Contribute to Declining Scholarly Document Accessibility in the Last Decade](https://doi.org/10.1145/3663548.3675634). Kumar, Anukriti and Wang, Lucy Lu, Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2024.
9. [A Dataset of Alt Texts from HCI Publications: Analyses and Uses Towards Producing More Descriptive Alt Texts of Data Visualizations in Scientific Papers](https://doi.org/10.1145/3517428.3544796). Chintalapati, Sanjana Shivani et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2022. [[Code](https://github.com/allenai/hci-alt-texts)]
10. [Toward Supporting Quality Alt Text in Computing Publications](https://doi.org/10.1145/3493612.3520449). Williams, Candace et al., Proc. Int. Web All Conf. (W4A), 2022.
11. [Accessible Visualization via Natural Language Descriptions: A Four-Level Model of Semantic Content](https://doi.org/10.1109/TVCG.2021.3114770). Lundgard, Alan and Satyanarayan, Arvind, IEEE Trans. Vis. Comput. Graphics, 2022.
12. [Communicating Visualizations Without Visuals: Investigation of Visualization Alternative Text for People with Visual Impairments](https://doi.org/10.1109/tvcg.2021.3114846). Jung, Crescentia et al., IEEE Trans. Vis. Comput. Graphics, 2022.
13. [WCAG 2.1 – Info and Relationships (1.3.1)](https://www.w3.org/TR/WCAG21/#info-and-relationships). W3C, 2018.
14. [`Person, Shoes, Tree. Is the Person Naked?' What People with Vision Impairments Want in Image Descriptions](https://doi.org/10.1145/3313831.3376404). Stangl, Abigale et al., Proc. CHI Conf. Human Factors Comput. Syst, 2020.
15. [Going Beyond One-Size-Fits-All Image Descriptions to Satisfy the Information Wants of People Who Are Blind or Have Low Vision](https://doi.org/10.1145/3441852.3471233). Stangl, Abigale et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2021.
16. [Context Matters for Image Descriptions for Accessibility: Challenges for Referenceless Evaluation Metrics](https://doi.org/10.18653/v1/2022.emnlp-main.309). Kreiss, Elisa et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2022.
17. [WebInSight: Making Web Images Accessible](https://doi.org/10.1145/1168987.1169018). Bigham, Jeffrey P. et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2006.
18. [Caption Crawler: Enabling Reusable Alternative Text Descriptions Using Reverse Image Search](https://doi.org/10.1145/3173574.3174092). Guinness, Darren et al., Proc. CHI Conf. Human Factors Comput. Syst, 2018.
19. [Automatic Alt-Text: Computer-Generated Image Descriptions for Blind Users on a Social Network Service](https://doi.org/10.1145/2998181.2998364). Wu, Shaomei et al., Proc. ACM Conf. Comput. Supported Coop. Work Social Comput. (CSCW), 2017.
20. [Show and Tell: A Neural Image Caption Generator](https://scholar.google.com/scholar?q=%22Show%20and%20Tell%3A%20A%20Neural%20Image%20Caption%20Generator%22). Vinyals, Oriol et al., Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2015.
21. [Bottom-Up and Top-Down Attention for Image Captioning and Visual Question Answering](https://scholar.google.com/scholar?q=%22Bottom-Up%20and%20Top-Down%20Attention%20for%20Image%20Captioning%20and%20Visual%20Question%20Answering%22). Anderson, Peter et al., Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2018.
22. [Learning Transferable Visual Models from Natural Language Supervision](https://scholar.google.com/scholar?q=%22Learning%20Transferable%20Visual%20Models%20from%20Natural%20Language%20Supervision%22). Radford, Alec et al., Proc. Int. Conf. Mach. Learn. (ICML), 2021.
23. [BLIP: Bootstrapping Language-Image Pre-Training for Unified Vision-Language Understanding and Generation](https://arxiv.org/abs/2201.12086). Li, Junnan et al., Proc. Int. Conf. Mach. Learn. (ICML), 2022. [[Code](https://github.com/salesforce/BLIP)]
24. [Flamingo: A Visual Language Model for Few-Shot Learning](https://scholar.google.com/scholar?q=%22Flamingo%3A%20A%20Visual%20Language%20Model%20for%20Few-Shot%20Learning%22). Alayrac, Jean-Baptiste et al., Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2022.
25. [The Dawn of LMMs: Preliminary Explorations with GPT-4V(ision)](https://arxiv.org/abs/2309.17421). Yang, Zhengyuan et al., arXiv preprint arXiv:2309.17421, 2023.
26. [Gemini: A Family of Highly Capable Multimodal Models](https://arxiv.org/abs/2312.11805). Gemini Team et al., arXiv preprint arXiv:2312.11805, 2023.
27. [Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631). Bai, Shuai et al., arXiv preprint arXiv:2511.21631, 2025.
28. [FigurA11y: AI Assistance for Writing Scientific Alt Text](https://doi.org/10.1145/3640543.3645212). Nikhil Singh et al., Proc. Int. Conf. Intell. User Interfaces (IUI), 2024. [[Code](https://github.com/allenai/figura11y)]
29. [Automated, Context-Aware Alt Text Generation for Educational Documents Using Large Language Models](https://doi.org/10.1145/3663547.3759748). Disha Baglodi et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
30. [Context-Aware, AI-Powered ALT Text Generation for Lecture Visuals: A Multimodal Approach via Slide Decks and Speech Transcripts](https://doi.org/10.1145/3797867.3829048). Turkarslan, Aybala et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
31. [Investigating Use Cases of AI-Powered Scene Description Applications for Blind and Low Vision People](https://doi.org/10.1145/3613904.3642211). Gonzalez Penuela, Ricardo E et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
32. [Evaluating Multimodal Language Models as Visual Assistants for Visually Impaired Users](https://doi.org/10.18653/v1/2025.acl-long.1260). Karamolegkou, Antonia et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2025.
33. [ChartCap: Mitigating Hallucination of Dense Chart Captioning](https://doi.org/10.1109/iccv51701.2025.01224). Lim, Junyoung et al., Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV), 2025.
34. [Do LVLMs Understand Charts? Analyzing and Correcting Factual Errors in Chart Captioning](https://doi.org/10.18653/v1/2024.findings-acl.41). Huang, Kung-Hsiang et al., Findings Assoc. Comput. Linguistics: ACL, 2024.
35. [Benchmarking PDF Accessibility Evaluation: A Dataset and Framework for Assessing Automated and LLM-Based Approaches for Accessibility Testing](https://arxiv.org/abs/2509.18965). Kumar, Anukriti et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
36. [Surfacing Variations to Calibrate Perceived Reliability of MLLM-Generated Image Descriptions](https://doi.org/10.1145/3663547.3746393). Chen, Meng et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
37. [ImageExplorer: Multi-Layered Touch Exploration to Encourage Skepticism Towards Imperfect AI-Generated Image Captions](https://doi.org/10.1145/3491102.3501966). Lee, Jaewook et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
38. [Reference-Based Metrics Are Biased Against Blind and Low-Vision Users' Image Description Preferences](https://doi.org/10.18653/v1/2024.nlp4pi-1.26). Kapur, Rhea and Kreiss, Elisa, Proc. Workshop NLP for Positive Impact, 2024.
39. [Chart-to-Text: A Large-Scale Benchmark for Chart Summarization](https://doi.org/10.18653/v1/2022.acl-long.277). Kantharaj, Shankar et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2022. [[Code](https://github.com/vis-nlp/Chart-to-text)]
40. [VisText: A Benchmark for Semantically Rich Chart Captioning](https://doi.org/10.18653/v1/2023.acl-long.401). Tang, Benny et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2023. [[Code](https://github.com/mitvis/vistext)]
41. [ToTTo: A Controlled Table-To-Text Generation Dataset](https://doi.org/10.18653/v1/2020.emnlp-main.89). Ankur Parikh et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2020. [[Code](https://github.com/google-research-datasets/ToTTo)]
42. [A Diagram Is Worth a Dozen Images](https://arxiv.org/abs/1603.07396). Kembhavi, Aniruddha et al., Proc. Eur. Conf. Comput. Vis. (ECCV), 2016.
43. [Rich Screen Reader Experiences for Accessible Data Visualization](https://doi.org/10.1111/cgf.14519). Zong, Jonathan et al., Comput. Graph. Forum, 2022.
44. [VoxLens: Making Online Data Visualizations Accessible with an Interactive JavaScript Plug-In](https://doi.org/10.1145/3491102.3517431). Sharif, Ather et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
45. [MAIDR: Making Statistical Visualizations Accessible with Multimodal Data Representation](https://doi.org/10.1145/3613904.3642730). Seo, JooYoung et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
46. [Accessible Visualization: Design Space, Opportunities, and Challenges](https://doi.org/10.1111/cgf.14298). Kim, N. W. et al., Comput. Graph. Forum, 2021.
47. [Chart Question Answering: State of the Art and Future Directions](https://doi.org/10.1111/cgf.14573). Hoque, Enamul et al., Comput. Graph. Forum, 2022.
48. [Natural Language Generation for Visualizations: State of the Art, Challenges and Future Directions](https://doi.org/10.1111/cgf.15266). Hoque, Enamul and Islam, Mohammed Saidul, Comput. Graph. Forum, 2024.
49. [From Pixels to Insights: A Survey on Automatic Chart Understanding in the Era of Large Foundation Models](https://arxiv.org/abs/2403.12027). Huang, Kung-Hsiang et al., IEEE Trans. Knowl. Data Eng, 2024.
50. [Beyond Vision Impairments: Redefining the Scope of Accessible Data Representations](https://doi.org/10.1109/tvcg.2024.3356566). Wimer, Brianna Lynn et al., IEEE Trans. Vis. Comput. Graphics, 2024.
51. [Chart Accessibility: A Review of Current Alt Text Generation](https://doi.org/10.1109/access.2025.3571626). Yan, Chuqiao et al., IEEE Access, 2025.
52. [Do Large Multimodal Models Solve Caption Generation for Scientific Figures? Lessons Learned from SciCap Challenge 2023](https://doi.org/10.1162/tacl.a.653). Hsu, Ting-Yao et al., Trans. Assoc. Comput. Linguistics, 2026.
53. [A Scoping Review of Human–Computer Interaction Research on the Accessibility of Data Visualizations: New Technologies, Procedures, and Designs](https://doi.org/10.1145/3797867.3829030). Hassan, Saad et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
54. [Images Tutorial](https://www.w3.org/WAI/tutorials/images/). Eric Eggert et al., 2022.
55. [Alternative Text](https://webaim.org/techniques/alttext/). WebAIM (Web Accessibility In Mind), 2021.
56. [Alternative Text Decision Tree](https://www.w3.org/WAI/tutorials/images/decision-tree/). W3C WAI, 2023.
57. [MathML for Accessibility](https://www.w3.org/Math/). World Wide Web Consortium (W3C), 2014.
58. [Advancing the Taxonomy for Writing Alternative Text Based on Image Type, Context, and Complexity](https://doi.org/10.1145/3800424.3800440). Martincic, Isabella, Proc. Int. Web All Conf. (W4A), 2026.
59. [Images Tutorial – Decorative and Redundant Images](https://www.w3.org/WAI/tutorials/images/decorative/). W3C WAI, 2023.
60. [Images Tutorial – Functional Images](https://www.w3.org/WAI/tutorials/images/functional/). W3C WAI, 2023.
61. [Rich Representations of Visual Content for Screen Reader Users](https://doi.org/10.1145/3173574.3173633). Morris, Meredith Ringel et al., Proc. CHI Conf. Human Factors Comput. Syst, 2018.
62. ["It's Complicated": Negotiating Accessibility and (Mis)Representation in Image Descriptions of Race, Gender, and Disability](https://doi.org/10.1145/3411764.3445498). Bennett, Cynthia L. et al., Proc. CHI Conf. Human Factors Comput. Syst, 2021.
63. ["That's in the Eye of the Beholder": Layers of Interpretation in Image Descriptions for Fictional Representations of People with Disabilities](https://doi.org/10.1145/3441852.3471222). James Edwards, Emory et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2021.
64. [Understanding Screen-Reader Users' Experiences with Online Data Visualizations](https://doi.org/10.1145/3441852.3471202). Sharif, Ather et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2021.
65. [The Accessibility of Data Visualizations on the Web for Screen Reader Users: Practices and Experiences During COVID-19](https://doi.org/10.1145/3557899). Fan, Danyang et al., ACM Trans. Accessible Comput, 2023.
66. [How Do Low-Vision Individuals Experience Information Visualization?](https://doi.org/10.1145/3613904.3642188). Wang, Yanan et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
67. [Towards Enhancing Low Vision Usability of Data Charts on Smartphones](https://doi.org/10.1109/tvcg.2024.3456348). Prakash, Yash et al., IEEE Trans. Vis. Comput. Graphics, 2025.
68. [Understanding Blind People's Experiences with Computer-Generated Captions of Social Media Images](https://scholar.google.com/scholar?q=%22Understanding%20Blind%20People%27s%20Experiences%20with%20Computer-Generated%20Captions%20of%20Social%20Media%20Images%22). MacLeod, Haley et al., Proc. CHI Conf. Human Factors Comput. Syst, 2017.
69. [From Provenance to Aberrations: Image Creator and Screen Reader User Perspectives on Alt Text for AI-Generated Images](https://doi.org/10.1145/3613904.3642325). Das, Maitraye et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
70. [Towards More Accessible Scientific PDFs for People with Visual Impairments: Step-by-Step PDF Remediation to Improve Tag Accuracy](https://arxiv.org/abs/2503.22216). Schmitt-Koopmann, Felix M. et al., Proc. CHI Conf. Human Factors Comput. Syst, 2025.
71. [What It Really Takes to Make an Academic PDF Accessible](https://doi.org/10.1145/3797867.3832768). Yin, Alyson et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
72. [Making Lecture Videos Accessible for Students Who Are Blind or Have Low Vision Through AI-Assisted Navigation and Visual Question Answering](https://doi.org/10.1145/3663547.3746349). Anderer, Katharina et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
73. [Context-Aware Image Descriptions for Web Accessibility](https://doi.org/10.1145/3663548.3675658). Gubbi Mohanbabu, Ananya and Pavel, Amy, Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2024.
74. [Labeling Images with a Computer Game](https://doi.org/10.1145/985692.985733). von Ahn, Luis and Dabbish, Laura, Proc. CHI Conf. Human Factors Comput. Syst, 2004.
75. [Interactive SIGHT into Information Graphics](https://doi.org/10.1145/1805986.1806009). Demir, Seniz et al., Proc. Int. Web All Conf. (W4A), 2010.
76. [Chart-to-Text: Generating Natural Language Descriptions for Charts by Adapting the Transformer Model](https://doi.org/10.18653/v1/2020.inlg-1.20). Obeid, Jason and Hoque, Enamul, Proc. Int. Conf. Natural Lang. Gener. (INLG), 2020. [[Code](https://github.com/JasonObeid/Chart2Text)]
77. [Widget Captioning: Generating Natural Language Description for Mobile User Interface Elements](https://doi.org/10.18653/v1/2020.emnlp-main.443). Li, Yang et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2020. [[Code](https://github.com/google-research-datasets/widget-caption)]
78. [Oscar: Object-Semantics Aligned Pre-Training for Vision-Language Tasks](https://scholar.google.com/scholar?q=%22Oscar%3A%20Object-Semantics%20Aligned%20Pre-Training%20for%20Vision-Language%20Tasks%22). Li, Xiujun et al., Proc. Eur. Conf. Comput. Vis. (ECCV), 2020.
79. [AltChart: Enhancing VLM-Based Chart Summarization Through Multi-Pretext Tasks](https://scholar.google.com/scholar?q=%22AltChart%3A%20Enhancing%20VLM-Based%20Chart%20Summarization%20Through%20Multi-Pretext%20Tasks%22). Moured, Omar et al., Proc. Int. Conf. Document Anal. Recognit. (ICDAR), 2024.
80. [ChartGemma: Visual Instruction-Tuning for Chart Reasoning in the Wild](https://arxiv.org/abs/2407.04172). Masry, Ahmed et al., Proc. Int. Conf. Comput. Linguistics (COLING): Industry Track, 2025. [[Code](https://github.com/vis-nlp/ChartGemma)]
81. [TableNarrator: Making Image Tables Accessible to Blind and Low Vision People](https://doi.org/10.1145/3706598.3714329). Mo, Ye et al., Proc. CHI Conf. Human Factors Comput. Syst, 2025.
82. [Designing Tools for High-Quality Alt Text Authoring](https://doi.org/10.1145/3441852.3471207). Mack, Kelly et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2021.
83. [Alt4Blind: A User Interface to Simplify Charts Alt-Text Creation](https://doi.org/10.1007/978-3-031-62846-7_35). Moured, Omar et al., Proc. Int. Conf. Comput. Helping People Special Needs (ICCHP), 2024.
84. [The PRISMA 2020 Statement: An Updated Guideline for Reporting Systematic Reviews](https://scholar.google.com/scholar?q=%22The%20PRISMA%202020%20Statement%3A%20An%20Updated%20Guideline%20for%20Reporting%20Systematic%20Reviews%22). Page, Matthew J et al., BMJ, 2021.
85. [Im2Text: Describing Images Using 1 Million Captioned Photographs](https://scholar.google.com/scholar?q=%22Im2Text%3A%20Describing%20Images%20Using%201%20Million%20Captioned%20Photographs%22). Ordonez, Vicente et al., Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2011.
86. [From Image Descriptions to Visual Denotations: New Similarity Metrics for Semantic Inference Over Event Descriptions](https://doi.org/10.1162/tacl_a_00166). Young, Peter et al., Trans. Assoc. Comput. Linguistics, 2014.
87. [Conceptual Captions: A Cleaned, Hypernymed, Image Alt-Text Dataset for Automatic Image Captioning](https://doi.org/10.18653/v1/P18-1238). Sharma, Piyush et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2018. [[Code](https://github.com/google-research-datasets/conceptual-captions)]
88. [Captioning Images Taken by People Who Are Blind](https://doi.org/10.1007/978-3-030-58520-4_25). Gurari, Danna et al., Proc. Eur. Conf. Comput. Vis. (ECCV), 2020.
89. [Grounding Answers for Visual Questions Asked by Visually Impaired People](https://doi.org/10.1109/CVPR52688.2022.01851). Chen, Chongyan et al., Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2022.
90. [Alt-Text with Context: Improving Accessibility for Images on Twitter](https://arxiv.org/abs/2305.14779). Srivatsan, Nikita et al., Proc. Int. Conf. Learn. Represent. (ICLR), 2024.
91. [FigureQA: An Annotated Figure Dataset for Visual Reasoning](https://arxiv.org/abs/1710.07300). Samira Ebrahimi Kahou et al., arXiv preprint arXiv:1710.07300, 2017. [[Code](https://github.com/Maluuba/FigureQA)]
92. [SciCap: Generating Captions for Scientific Figures](https://doi.org/10.18653/v1/2021.findings-emnlp.277). Hsu, Ting-Yao et al., Findings Assoc. Comput. Linguistics: EMNLP, 2021. [[Code](https://github.com/tingyaohsu/SciCap)]
93. [ChartQA: A Benchmark for Question Answering About Charts with Visual and Logical Reasoning](https://doi.org/10.18653/v1/2022.findings-acl.177). Masry, Ahmed et al., Findings Assoc. Comput. Linguistics: ACL, 2022. [[Code](https://github.com/vis-nlp/ChartQA)]
94. [MMC: Advancing Multimodal Chart Understanding with Large-Scale Instruction Tuning](https://doi.org/10.18653/v1/2024.naacl-long.70). Liu, Fuxiao et al., Proc. Conf. North Amer. Chapter Assoc. Comput. Linguistics (NAACL), 2024. [[Code](https://github.com/FuxiaoLiu/MMC)]
95. [SciFIBench: Benchmarking Large Multimodal Models for Scientific Figure Interpretation](https://doi.org/10.52202/079017-0593). Roberts, Jonathan et al., Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2024. [[Code](https://github.com/jonathan-roberts1/SciFIBench)]
96. [Compositional Semantic Parsing on Semi-Structured Tables](https://doi.org/10.3115/v1/P15-1142). Pasupat, Panupong and Liang, Percy, Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2015. [[Code](https://github.com/ppasupat/WikiTableQuestions)]
97. [TabFact: A Large-Scale Dataset for Table-Based Fact Verification](https://arxiv.org/abs/1909.02164). Chen, Wenhu et al., Proc. Int. Conf. Learn. Represent. (ICLR), 2020. [[Code](https://github.com/wenhuchen/Table-Fact-Checking)]
98. [Image-Based Table Recognition: Data, Model, and Evaluation](https://arxiv.org/abs/1911.10683). Zhong, Xu et al., Proc. Eur. Conf. Comput. Vis. (ECCV), 2020. [[Code](https://github.com/ibm-aur-nlp/PubTabNet)]
99. [AI2D-RST: A Multimodal Corpus of 1000 Primary School Science Diagrams](https://doi.org/10.1007/s10579-020-09517-1). Hiippala, Tuomo et al., Lang. Resour. Eval, 2021. [[Code](https://github.com/thiippal/AI2D-RST)]
100. [Accessible Alt-Text Generation of 2D Graphs with Multimodal LLMs: Comparison and Evaluation](https://doi.org/10.1007/978-3-032-38407-2_59). Cardia, Marco et al., Proc. Int. Conf. Artif. Neural Netw. (ICANN), 2026.
101. [Altogether: Image Captioning via Re-Aligning Alt-Text](https://doi.org/10.18653/v1/2024.emnlp-main.1075). Xu, Hu et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2024.
102. [GPT-4 as an Effective Zero-Shot Evaluator for Scientific Figure Captions](https://doi.org/10.18653/v1/2023.findings-emnlp.363). Hsu, Ting-Yao et al., Findings Assoc. Comput. Linguistics: EMNLP, 2023.
103. [ChartInstruct: Instruction Tuning for Chart Comprehension and Reasoning](https://doi.org/10.18653/v1/2024.findings-acl.619). Masry, Ahmed et al., Findings Assoc. Comput. Linguistics: ACL, 2024.
104. [Improving Web Accessibility With an LLM-Based Tool: A Preliminary Evaluation for STEM Images](https://doi.org/10.1109/ACCESS.2025.3577519). Pedemonte, Giacomo et al., IEEE Access, 2025.
105. [Identity-Based Description Bias in AI-Generated Alternative Text](https://doi.org/10.18653/2026.findings-emnlp.12). Warren, Jane et al., Findings Assoc. Comput. Linguistics: EMNLP, 2026.
106. [DePlot: One-Shot Visual Language Reasoning by Plot-to-Table Translation](https://arxiv.org/abs/2212.10505). Fangyu Liu et al., Findings Assoc. Comput. Linguistics: ACL, 2023. [[Code](https://github.com/google-research/google-research/tree/master/deplot)]
107. [Automatic Logical Forms Improve Fidelity in Table-to-Text Generation](https://scholar.google.com/scholar?q=%22Automatic%20Logical%20Forms%20Improve%20Fidelity%20in%20Table-to-Text%20Generation%22). Alonso, I\ nigo and Agirre, Eneko, Expert Syst. Appl, 2024.
108. [Arrow-Guided VLM: Enhancing Flowchart Understanding via Arrow Direction Encoding](https://arxiv.org/abs/2505.07864). Omasa, Takamitsu et al., arXiv preprint arXiv:2505.07864, 2025.
109. [A Graph-Based Approach for Multi-Modal Question Answering from Flowcharts in Telecom Documents](https://arxiv.org/abs/2507.22938). Soman, Sumit et al., arXiv preprint arXiv:2507.22938, 2025.
110. [Axessibility: A LaTeX Package for Mathematical Formulae Accessibility in PDF Documents](https://doi.org/10.1145/3234695.3241029). Ahmetovic, Dragan et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2018.
111. [Chinese Spelling Text Generation of Mathematical Formulas](https://scholar.google.com/scholar?q=%22Chinese%20Spelling%20Text%20Generation%20of%20Mathematical%20Formulas%22). Dong, Su et al., Proc. IEEE Int. Conf. Acoust., Speech Signal Process. (ICASSP), 2022.
112. [Unblind Your Apps: Predicting Natural-Language Labels for Mobile GUI Components by Deep Learning](https://doi.org/10.1145/3377811.3380327). Chen, Jieshan et al., Proc. IEEE/ACM Int. Conf. Softw. Eng. (ICSE), 2020.
113. [MCM-DPO: Multifaceted Cross-Modal Direct Preference Optimization for Alt-Text Generation](https://doi.org/10.1145/3746027.3754805). Fu, Jinlan et al., Proc. ACM Int. Conf. Multimedia, 2025.
114. [Caption: Generating Informative Content Labels for Image Buttons Using Next-Screen Context](https://doi.org/10.1145/3746058.3758413). Zhong, Mingyuan et al., Adjunct Proc. ACM Symp. User Interface Softw. Technol. (UIST), 2025.
115. [Toward Mixed-Ability Social Inclusion: Investigating VLM as a Sticker Interpreter for BLV Users in Online Group Chat](https://doi.org/10.1145/3797867.3829003). Tang, Kaiyuan et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
116. [Ga11y: An Automated GIF Annotation System for Visually Impaired Users](https://doi.org/10.1145/3491102.3502092). Zhang, Mingrui Ray et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
117. [AltAuthor: A Context-Aware Alt Text Authoring Tool with Image Classification and LMM-Powered Accessibility Compliance](https://doi.org/10.1145/3708557.3716366). Song, Hyungwoo et al., Proc. Int. Conf. Intell. User Interfaces (IUI), 2025.
118. [Altify: Shift-Left Icon Alt-Text for Mobile App Developers](https://doi.org/10.1145/3800424.3800427). Haque, Sabrina and Csallner, Christoph, Proc. Int. Web All Conf. (W4A), 2026.
119. [Chart-Text: A Fully Automated Chart Image Descriptor](https://arxiv.org/abs/1812.10636). Balaji, Abhijit et al., arXiv preprint arXiv:1812.10636, 2018.
120. [Alt-Texify: A Pipeline to Generate Alt-Text from SVG Visualizations](https://doi.org/10.5220/0010994600003176). Belle, Aspen et al., Proc. Int. Joint Conf. Comput. Vis., Imaging Comput. Graph. Theory Appl. (VISIGRAPP): IVAPP, 2022.
121. [AltGosling: Automatic Generation of Text Descriptions for Accessible Genomics Data Visualization](https://doi.org/10.1093/bioinformatics/btae670). Smits, Thomas C. et al., Bioinformatics, 2024.
122. [Visualizing for the Non-Visual: Enabling the Visually Impaired to Use Visualization](https://doi.org/10.1111/cgf.13686). Choi, Jinho et al., Comput. Graph. Forum, 2019.
123. [MatCha: Enhancing Visual Language Pretraining with Math Reasoning and Chart Derendering](https://doi.org/10.18653/v1/2023.acl-long.714). Liu, Fangyu et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2023. [[Code](https://github.com/google-research/google-research/tree/master/deplot)]
124. [VizAbility: Enhancing Chart Accessibility with LLM-Based Conversational Interaction](https://doi.org/10.1145/3654777.3676414). Gorniak, Joshua et al., Proc. ACM Symp. User Interface Softw. Technol. (UIST), 2024.
125. [MatplotAlt: A Python Library for Adding Alt Text to Matplotlib Figures in Computational Notebooks](https://doi.org/10.1111/cgf.70119). Nylund, Kai et al., Comput. Graph. Forum, 2025. [[Code](https://github.com/make4all/matplotalt)]
126. [EnTable: Rewriting Web Data Sets as Accessible Tables](https://doi.org/10.1145/2700648.2811344). Gardiner, Steven et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2015.
127. [Find and Seek: Assessing the Impact of Table Navigation on Information Look-Up with a Screen Reader](https://doi.org/10.1145/3342282). Williams, Kristin et al., ACM Trans. Accessible Comput, 2019.
128. [Table-to-Text Generation by Structure-Aware seq2seq Learning](https://scholar.google.com/scholar?q=%22Table-to-Text%20Generation%20by%20Structure-Aware%20seq2seq%20Learning%22). Liu, Tianyu et al., Proc. AAAI Conf. Artif. Intell, 2018.
129. [SciGen: A Dataset for Reasoning-Aware Text Generation from Scientific Tables](https://scholar.google.com/scholar?q=%22SciGen%3A%20A%20Dataset%20for%20Reasoning-Aware%20Text%20Generation%20from%20Scientific%20Tables%22). Moosavi, Nafise Sadat et al., Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2021.
130. [Investigating Table-to-Text Generation Capabilities of Large Language Models in Real-World Information Seeking Scenarios](https://scholar.google.com/scholar?q=%22Investigating%20Table-to-Text%20Generation%20Capabilities%20of%20Large%20Language%20Models%20in%20Real-World%20Information%20Seeking%20Scenarios%22). Zhao, Yilun et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2023.
131. [Summarization of Diagrams in Documents](https://scholar.google.com/scholar?q=%22Summarization%20of%20Diagrams%20in%20Documents%22). Futrelle, Robert P, Advances in Automated Text Summarization, 1999.
132. [End-to-End Solution for Accessible Chemical Diagrams](https://doi.org/10.1145/2745555.2746667). Sorge, Volker et al., Proc. Int. Web All Conf. (W4A), 2015.
133. [Block Diagram-to-Text: Understanding Block Diagram Images by Generating Natural Language Descriptors](https://scholar.google.com/scholar?q=%22Block%20Diagram-to-Text%3A%20Understanding%20Block%20Diagram%20Images%20by%20Generating%20Natural%20Language%20Descriptors%22). Bhushan, Shreyanshu and Lee, Minho, Findings Assoc. Comput. Linguistics: AACL-IJCNLP, 2022.
134. [Follow the Flow: Fine-Grained Flowchart Attribution with Neurosymbolic Agents](https://scholar.google.com/scholar?q=%22Follow%20the%20Flow%3A%20Fine-Grained%20Flowchart%20Attribution%20with%20Neurosymbolic%20Agents%22). Suri, Manan et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2025.
135. [Zeno: Improving the Fidelity and Pedagogical Value of LLM-Generated Alt Text with BLV-Informed Guidelines and Iterative Prompting](https://doi.org/10.1145/3797867.3841231). Liu, Shuyuan et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
136. [AutoChemplete - Making Chemical Structural Formulas Accessible](https://doi.org/10.1145/3587281.3587293). Knaeble, Merlin et al., Proc. Int. Web All Conf. (W4A), 2023.
137. [SciCapenter: Supporting Caption Composition for Scientific Figures with Machine-Generated Captions and Ratings](https://doi.org/10.1145/3613905.3650738). Hsu, Ting-Yao et al., Ext. Abstr. CHI Conf. Human Factors Comput. Syst, 2024.
138. [ALAP: Accessible LaTeX Based Mathematical Document Authoring and Presentation](https://doi.org/10.1145/3290605.3300734). Manzoor, Ahtsham et al., Proc. CHI Conf. Human Factors Comput. Syst, 2019.
139. [Investigating Models for the Transcription of Mathematical Formulas in Images](https://scholar.google.com/scholar?q=%22Investigating%20Models%20for%20the%20Transcription%20of%20Mathematical%20Formulas%20in%20Images%22). Feichter, Christian and Schlippe, Tim, Appl. Sci, 2024.
140. [VizWiz: Nearly Real-Time Answers to Visual Questions](https://doi.org/10.1145/1805986.1806020). Bigham, Jeffrey P. et al., Proc. Int. Web All Conf. (W4A), 2010.
141. [VizWiz Grand Challenge: Answering Visual Questions from Blind People](https://scholar.google.com/scholar?q=%22VizWiz%20Grand%20Challenge%3A%20Answering%20Visual%20Questions%20from%20Blind%20People%22). Gurari, Danna et al., Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2018.
142. [BLIP-2: Bootstrapping Language-Image Pre-Training with Frozen Image Encoders and Large Language Models](https://scholar.google.com/scholar?q=%22BLIP-2%3A%20Bootstrapping%20Language-Image%20Pre-Training%20with%20Frozen%20Image%20Encoders%20and%20Large%20Language%20Models%22). Li, Junnan et al., Proc. Int. Conf. Mach. Learn. (ICML), 2023.
143. [Making Memes Accessible](https://doi.org/10.1145/3308561.3353792). Gleason, Cole et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2019.
144. [Making GIFs Accessible](https://doi.org/10.1145/3373625.3417027). Gleason, Cole et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2020.
145. [Accessibility of Profile Pictures: Alt Text and Beyond to Express Identity Online](https://doi.org/10.1145/3544548.3580710). Mott, Martez E et al., Proc. CHI Conf. Human Factors Comput. Syst, 2023.
146. [Access to Interpretation: How Formal Cues Ground Interpretive Alt Text for Paintings](https://doi.org/10.1145/3772363.3798632). Zhong, Vera L. et al., Ext. Abstr. CHI Conf. Human Factors Comput. Syst, 2026.
147. [Context and Length Effects in Portuguese Alternative Text Generation](https://doi.org/10.1007/s10209-026-01395-8). Elisi\'ario, V\'ctor Alexsandro et al., Univ. Access Inf. Soc, 2026.
148. [Evaluating the Effectiveness of Automatic Image Captioning for Web Accessibility](https://doi.org/10.1007/s10209-022-00906-7). Leotta, Maurizio et al., Univ. Access Inf. Soc, 2023.
149. [An Epidemiology-Inspired Large-Scale Analysis of Android App Accessibility](https://scholar.google.com/scholar?q=%22An%20Epidemiology-Inspired%20Large-Scale%20Analysis%20of%20Android%20App%20Accessibility%22). Ross, Anne Spencer et al., ACM Trans. Accessible Comput, 2020.
150. [Screen Recognition: Creating Accessibility Metadata for Mobile Applications from Pixels](https://scholar.google.com/scholar?q=%22Screen%20Recognition%3A%20Creating%20Accessibility%20Metadata%20for%20Mobile%20Applications%20from%20Pixels%22). Zhang, Xiaoyi et al., Proc. CHI Conf. Human Factors Comput. Syst, 2021.
151. [Robust Annotation of Mobile Application Interfaces in Methods for Accessibility Repair and Enhancement](https://doi.org/10.1145/3242587.3242616). Zhang, Xiaoyi et al., Proc. ACM Symp. User Interface Softw. Technol. (UIST), 2018.
152. [Automatic Summary Generation for Scientific Data Charts](https://scholar.google.com/scholar?q=%22Automatic%20Summary%20Generation%20for%20Scientific%20Data%20Charts%22). Rabah A. Al-Zaidy et al., Proc. AAAI Workshop Scholarly Big Data, 2016.
153. [ChartOCR: Data Extraction from Charts Images via a Deep Hybrid Framework](https://scholar.google.com/scholar?q=%22ChartOCR%3A%20Data%20Extraction%20from%20Charts%20Images%20via%20a%20Deep%20Hybrid%20Framework%22). Luo, Junyu et al., Proc. IEEE/CVF Winter Conf. Appl. Comput. Vis. (WACV), 2021.
154. [Producing Accessible Statistics Diagrams in R](https://doi.org/10.1145/3058555.3058564). Fitzpatrick, Donal et al., Proc. Int. Web All Conf. (W4A), 2017.
155. [Accessible Text Descriptions for UpSet Plots](https://doi.org/10.1111/cgf.70102). McNutt, A. et al., Comput. Graph. Forum, 2025.
156. [Answering Questions About Charts and Generating Visual Explanations](https://doi.org/10.1145/3313831.3376467). Kim, Dae Hyun et al., Proc. CHI Conf. Human Factors Comput. Syst, 2020.
157. [UniChart: A Universal Vision-Language Pretrained Model for Chart Comprehension and Reasoning](https://doi.org/10.18653/v1/2023.emnlp-main.906). Masry, Ahmed et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2023. [[Code](https://github.com/vis-nlp/UniChart)]
158. [TinyChart: Efficient Chart Understanding with Program-of-Thoughts Learning and Visual Token Merging](https://doi.org/10.18653/v1/2024.emnlp-main.112). Zhang, Liang et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2024.
159. [Faithful Chart Summarization with ChaTS-Pi](https://doi.org/10.18653/v1/2024.acl-long.472). Krichene, Syrine et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2024.
160. [EncQA: Benchmarking Vision-Language Models on Visual Encodings for Charts](https://doi.org/10.1109/tvcg.2025.3634249). Mukherjee, Kushin et al., IEEE Trans. Vis. Comput. Graphics, 2025.
161. [Charts-of-Thought: Enhancing LLM Visualization Literacy Through Structured Data Extraction](https://doi.org/10.1109/tvcg.2025.3634813). Das, Amit Kumar et al., IEEE Trans. Vis. Comput. Graphics, 2026.
162. [SeeChart: Enabling Accessible Visualizations Through Interactive Natural Language Interface for People with Visual Impairments](https://doi.org/10.1145/3581641.3584099). Alam, Md Zubair Ibne et al., Proc. Int. Conf. Intell. User Interfaces (IUI), 2023.
163. [GeoVisA11y: An AI-Based Geovisualization Question-Answering System for Screen-Reader Users](https://doi.org/10.1145/3772318.3790334). Li, Chu et al., Proc. CHI Conf. Human Factors Comput. Syst, 2026.
164. [Exploring Chart Question Answering for Blind and Low Vision Users](https://doi.org/10.1145/3544548.3581532). Kim, Jiho et al., Proc. CHI Conf. Human Factors Comput. Syst, 2023.
165. [Making Charts Speak: LLM-Based Conversational Chart Question Answering for Blind and Low-Vision Users](https://doi.org/10.1145/3772363.3799030). Das, Amit Kumar et al., Ext. Abstr. CHI Conf. Human Factors Comput. Syst, 2026.
166. ["Explain What a Treemap Is": Exploratory Investigation of Strategies for Explaining Unfamiliar Chart to Blind and Low Vision Users](https://doi.org/10.1145/3544548.3581139). Kim, Gyeongri et al., Proc. CHI Conf. Human Factors Comput. Syst, 2023.
167. [MAIDR Meets AI: Exploring Multimodal LLM-Based Data Visualization Interpretation by and with Blind and Low-Vision Users](https://doi.org/10.1145/3663548.3675660). Seo, JooYoung et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2024.
168. [Rendering Tables in Audio: The Interaction of Structure and Reading Styles](https://doi.org/10.1145/1028630.1028635). Yesilada, Yeliz et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2004.
169. [What Makes Web Data Tables Accessible? Insights and a Tool for Rendering Accessible Tables for People with Visual Impairments](https://doi.org/10.1145/3491102.3517469). Wang, Yanan et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
170. [Handling Divergent Reference Texts When Evaluating Table-to-Text Generation](https://doi.org/10.18653/v1/P19-1483). Dhingra, Bhuwan et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2019. [[Code](https://github.com/google-research/language/tree/master/language/table_text_eval)]
171. [Global Table Extractor (GTE): A Framework for Joint Table Identification and Cell Structure Recognition Using Visual Context](https://scholar.google.com/scholar?q=%22Global%20Table%20Extractor%20%28GTE%29%3A%20A%20Framework%20for%20Joint%20Table%20Identification%20and%20Cell%20Structure%20Recognition%20Using%20Visual%20Context%22). Zheng, Xinyi et al., Proc. IEEE/CVF Winter Conf. Appl. Comput. Vis. (WACV), 2021.
172. [Automatic Generation of Explanatory Text from Flowchart Images in Patents](https://scholar.google.com/scholar?q=%22Automatic%20Generation%20of%20Explanatory%20Text%20from%20Flowchart%20Images%20in%20Patents%22). Nanba, Hidetsugu et al., Proc. Workshop Patent Text Mining Semantic Technol. (PatentSemTech), 2023.
173. [GenFlowchart: Parsing and Understanding Flowchart Using Generative AI](https://scholar.google.com/scholar?q=%22GenFlowchart%3A%20Parsing%20and%20Understanding%20Flowchart%20Using%20Generative%20AI%22). Abdul Arbaz et al., Proc. Int. Conf. Knowl. Sci. Eng. Manage. (KSEM), 2024.
174. [Authoring Web-Accessible Mathematical Diagrams](https://doi.org/10.1145/3587281.3587297). Austin, David and Sorge, Volker, Proc. Int. Web All Conf. (W4A), 2023.
175. [TADA: Making Node-Link Diagrams Accessible to Blind and Low-Vision People](https://doi.org/10.1145/3613904.3642222). Zhao, Yichun et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
176. [Exploring Generative AI to Support Disability Service Professionals in Writing Image Descriptions for HCI Science Figures](https://doi.org/10.1145/3663547.3759763). Iwamoto, Yugo et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
177. [Human vs LLM-Generated Alt Text for STEM Image Accessibility: A Comparative Study](https://doi.org/10.1145/3800424.3800457). Cardia, Marco et al., Proc. Int. Web All Conf. (W4A), 2026.
178. [Evaluating the Effectiveness of STEM Images Captioning](https://doi.org/10.1145/3677846.3677863). Leotta, Maurizio and Ribaudo, Marina, Proc. Int. Web All Conf. (W4A), 2024.
179. [Beyond Alternative Text and Tables: Comparative Analysis of Visualization Tools and Accessibility Methods](https://doi.org/10.1111/cgf.14833). Kim, N. W. et al., Comput. Graph. Forum, 2023.
180. [Chart Reader: Accessible Visualization Experiences Designed with Screen Reader Users](https://doi.org/10.1145/3544548.3581186). Thompson, John R et al., Proc. CHI Conf. Human Factors Comput. Syst, 2023.
181. [Data Navigator: An Accessibility-Centered Data Navigation Toolkit](https://doi.org/10.1109/tvcg.2023.3327393). Elavsky, Frank et al., IEEE Trans. Vis. Comput. Graphics, 2024.
182. [Azimuth: Designing Accessible Dashboards for Screen Reader Users](https://doi.org/10.1145/3597638.3608405). Srinivasan, Arjun et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2023.
183. [AutoVizuA11y: A Tool to Automate Screen Reader Accessibility in Charts](https://doi.org/10.1111/cgf.15099). Duarte, Diogo et al., Comput. Graph. Forum, 2024.
184. ["Customization Is Key": Reconfigurable Textual Tokens for Accessible Data Visualizations](https://doi.org/10.1145/3613904.3641970). Jones, Shuli et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024.
185. [Umwelt: Accessible Structured Editing of Multi-Modal Data Representations](https://doi.org/10.1145/3613904.3641996). Zong, Jonathan et al., Proc. CHI Conf. Human Factors Comput. Syst, 2024. [[Code](https://github.com/mitvis/umwelt)]
186. [Supporting Accessible Data Visualization Through Audio Data Narratives](https://doi.org/10.1145/3491102.3517678). Siu, Alexa et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
187. [Infosonics: Accessible Infographics for People Who Are Blind Using Sonification and Voice](https://doi.org/10.1145/3491102.3517465). Holloway, Leona M et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
188. [ChartA11y: Designing Accessible Touch Experiences of Visualizations with Blind Smartphone Users](https://doi.org/10.1145/3663548.3675611). Zhang, Zhuohao et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2024.
189. [TactualPlot: Spatializing Data as Sound Using Sensory Substitution for Touchscreen Accessibility](https://doi.org/10.1109/tvcg.2023.3326937). Chundury, Pramod et al., IEEE Trans. Vis. Comput. Graphics, 2024.
190. [Tactile Vega-Lite: Rapidly Prototyping Tactile Charts with Smart Defaults](https://doi.org/10.1145/3706598.3714132). Chen, Mengzhu (Katie) et al., Proc. CHI Conf. Human Factors Comput. Syst, 2025.
191. [Using Tactile Charts to Support Comprehension and Learning of Complex Visualizations for Blind and Low-Vision Individuals](https://doi.org/10.1109/tvcg.2025.3633874). He, Tingying et al., IEEE Trans. Vis. Comput. Graphics, 2026.
192. [From Vision to Touch: Bridging Visual and Tactile Principles for Accessible Data Representation](https://doi.org/10.1109/tvcg.2025.3634254). Marriott, Kim et al., IEEE Trans. Vis. Comput. Graphics, 2026.
193. [When Refreshable Tactile Displays Meet Conversational Agents: Investigating Accessible Data Presentation and Analysis with Touch and Speech](https://doi.org/10.1109/tvcg.2024.3456358). Reinders, Samuel et al., IEEE Trans. Vis. Comput. Graphics, 2025.
194. [Benthic: Perceptually Congruent Structures for Accessible Charts and Diagrams](https://doi.org/10.1145/3663547.3746342). Mei, Catherine et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
195. [Towards Understanding Sensory Substitution for Accessible Visualization: An Interview Study](https://doi.org/10.1109/tvcg.2021.3114829). Chundury, Pramod et al., IEEE Trans. Vis. Comput. Graphics, 2022.
196. [Visualization Accessibility in the Wild: Challenges Faced by Visualization Designers](https://doi.org/10.1145/3491102.3517630). Joyner, Shakila Cherise S et al., Proc. CHI Conf. Human Factors Comput. Syst, 2022.
197. [Understanding and Reducing the Challenges Faced by Creators of Accessible Online Data Visualizations](https://doi.org/10.1145/3663548.3675625). Sharif, Ather et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2024.
198. [How the Alt Text Gets Made: What Roles and Processes of Alt Text Creation Can Teach Us About Inclusive Imagery](https://doi.org/10.1145/3587469). Edwards, Emory J. et al., ACM Trans. Accessible Comput, 2023.
199. [WATAA: Web Alternative Text Authoring Assistant for Improving Web Content Accessibility](https://doi.org/10.1145/3581754.3584127). Jeong, Hyeonhak et al., Proc. Int. Conf. Intell. User Interfaces (IUI), 2023.
200. [AltCAT: An Alt Text Authoring Tool with Automatic Generation and Culturally-Aware Translation](https://doi.org/10.1145/3663547.3759732). Song, Hyungwoo et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
201. [ALADDIN: Efficient, High-Quality, AI-Assisted, Human-in-the-Loop ALT Text Generator](https://doi.org/10.1145/3800424.3800439). Baglodi, Disha et al., Proc. Int. Web All Conf. (W4A), 2026.
202. [Building the Habit of Authoring Alt Text: Design for Making a Change](https://doi.org/10.1145/3597638.3614495). Bellscheidt, Selah et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2023.
203. [Development and Evaluation of a Tool for Assisting Content Creators in Making PDF Files More Accessible](https://doi.org/10.1145/3507661). Pradhan, Debashish et al., ACM Trans. Accessible Comput, 2022.
204. [Accessible PDFs: Applying Artificial Intelligence for Automated Remediation of STEM PDFs](https://doi.org/10.1145/3517428.3550407). Schmitt-Koopmann, Felix M. et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2022.
205. [SciA11y: Converting Scientific Papers to Accessible HTML](https://doi.org/10.1145/3441852.3476545). Wang, Lucy Lu et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2021.
206. [Use of LLMs in Preparing Accessible Scientific Papers](https://arxiv.org/abs/2508.00826). Doami, Allison et al., arXiv preprint arXiv:2508.00826, 2025.
207. [AltGen: AI-Driven Alt Text Generation for Enhancing EPUB Accessibility](https://doi.org/10.1145/3730436.3730449). Shen, Yixian et al., Proc. Int. Conf. Artif. Intell. Comput. Intell. (AICI), 2025.
208. [Slide Gestalt: Automatic Structure Extraction in Slide Decks for Non-Visual Access](https://doi.org/10.1145/3544548.3580921). Peng, Yi-Hao et al., Proc. CHI Conf. Human Factors Comput. Syst, 2023.
209. [Developing and Deploying a Real-World Solution for Accessible Slide Reading and Authoring for Blind Users](https://doi.org/10.1145/3597638.3608418). Zhang, Zhuohao et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2023.
210. [AccessGuru: Leveraging LLMs to Detect and Correct Web Accessibility Violations in HTML Code](https://doi.org/10.1145/3663547.3746360). Fathallah, Nadeen et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2025.
211. [ScreenAudit: Detecting Screen Reader Accessibility Errors in Mobile Apps Using Large Language Models](https://scholar.google.com/scholar?q=%22ScreenAudit%3A%20Detecting%20Screen%20Reader%20Accessibility%20Errors%20in%20Mobile%20Apps%20Using%20Large%20Language%20Models%22). Zhong, Mingyuan et al., Proc. CHI Conf. Human Factors Comput. Syst, 2025.
212. [PhotoTalk: An LLM-Based Photo Album Browsing Assistance with Chatbot for People with Visual Impairments](https://doi.org/10.1007/s10209-026-01369-w). Lee, Yunjung et al., Univ. Access Inf. Soc, 2026.
213. [Querying Multimodal Scientific Papers with AI: Practices and Preferences Across Blind, Low-Vision, and Sighted Scientists](https://doi.org/10.1145/3797867.3829024). Chheda-Kothary, Arnavi et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
214. [Richer Alt Text in Word and PowerPoint, Powered by Generative AI](https://techcommunity.microsoft.com/blog/Microsoft365InsiderBlog/richer-alt-text-in-word-and-powerpoint-powered-by-generative-ai/4466593). Salma, Shireen, Microsoft 365 Insider Blog.
215. [Add Alternative Text to a Shape, Picture, Chart, SmartArt Graphic, or Other Object](https://support.microsoft.com/en-us/office/add-alternative-text-to-a-shape-picture-chart-smartart-graphic-or-other-object-44989b2a-903c-4d9a-b742-6a75b451c669). Microsoft.
216. [Frequently Asked Questions About AI-Generated Alt Text](https://support.microsoft.com/en-us/accessibility/copilot/frequently-asked-questions-about-ai-generated-alt-text). Microsoft.
217. [PDF Accessibility Auto-Tag API: Overview](https://developer.adobe.com/document-services/docs/overview/pdf-accessibility-auto-tag-api/). Adobe.
218. [Use VoiceOver Recognition on Your iPhone or iPad](https://support.apple.com/111799). Apple.
219. [5 Products and Features that Make the Digital World More Accessible](https://blog.google/outreach-initiatives/accessibility/global-accessibility-awareness-day-google-product-update/). Robinson, Jerry, The Keyword (Google blog), 2023.
220. [Android Accessibility: Vision Tools (TalkBack and Lookout Image Q&A)](https://www.android.com/accessibility/vision/). Google.
221. [Seeing AI App Launches on Android, Including New and Updated Features and New Languages](https://blogs.microsoft.com/accessibility/seeing-ai-app-launches-on-android-including-new-and-updated-features-and-new-languages/). Microsoft, Microsoft Accessibility Blog.
222. [Announcing `Be My AI', Soon Available for Hundreds of Thousands of Be My Eyes Users](https://www.bemyeyes.com/?p=6455). Be My Eyes, 2023.
223. [Be My Eyes: Accessibility and Visual Assistance](https://www.bemyeyes.com/). Be My Eyes, Inc..
224. [When More Words Say Less: Decoupling Length and Specificity in Image Description Evaluation](https://arxiv.org/abs/2601.04609). Kapur, Rhea et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2026.
225. [BLEU: A Method for Automatic Evaluation of Machine Translation](https://doi.org/10.3115/1073083.1073135). Papineni, Kishore et al., Proc. Annu. Meeting Assoc. Comput. Linguistics (ACL), 2002. [[Code](https://github.com/salaniz/pycocoevalcap)]
226. [ROUGE: A Package for Automatic Evaluation of Summaries](https://scholar.google.com/scholar?q=%22ROUGE%3A%20A%20Package%20for%20Automatic%20Evaluation%20of%20Summaries%22). Lin, Chin-Yew, Proc. ACL Workshop Text Summarization Branches Out, 2004.
227. [METEOR: An Automatic Metric for MT Evaluation with Improved Correlation with Human Judgments](https://scholar.google.com/scholar?q=%22METEOR%3A%20An%20Automatic%20Metric%20for%20MT%20Evaluation%20with%20Improved%20Correlation%20with%20Human%20Judgments%22). Banerjee, Satanjeev and Lavie, Alon, Proc. ACL Workshop Intrinsic Extrinsic Eval. Measures Mach. Transl. Summarization, 2005.
228. [CIDEr: Consensus-Based Image Description Evaluation](https://scholar.google.com/scholar?q=%22CIDEr%3A%20Consensus-Based%20Image%20Description%20Evaluation%22). Vedantam, Ramakrishna et al., Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2015.
229. [SPICE: Semantic Propositional Image Caption Evaluation](https://scholar.google.com/scholar?q=%22SPICE%3A%20Semantic%20Propositional%20Image%20Caption%20Evaluation%22). Anderson, Peter et al., Proc. Eur. Conf. Comput. Vis. (ECCV), 2016.
230. [BERTScore: Evaluating Text Generation with BERT](https://arxiv.org/abs/1904.09675). Zhang, Tianyi et al., Proc. Int. Conf. Learn. Represent. (ICLR), 2020. [[Code](https://github.com/Tiiiger/bert_score)]
231. [CLIPScore: A Reference-Free Evaluation Metric for Image Captioning](https://doi.org/10.18653/v1/2021.emnlp-main.595). Hessel, Jack et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2021. [[Code](https://github.com/jmhessel/clipscore)]
232. [Updating CLIP to Prefer Descriptions Over Captions](https://doi.org/10.18653/v1/2024.emnlp-main.1125). Zur, Amir et al., Proc. Conf. Empirical Methods Natural Lang. Process. (EMNLP), 2024.
233. [Increasing Web Accessibility by Automatically Judging Alternative Text Quality](https://doi.org/10.1145/1216295.1216364). Bigham, Jeffrey P., Proc. Int. Conf. Intell. User Interfaces (IUI), 2007.
234. [Combining Semantic Tools for Automatic Evaluation of Alternative Texts](https://doi.org/10.1145/3315002.3317558). Duarte, Carlos et al., Proc. Int. Web All Conf. (W4A), 2019.
235. [Acrolinx: A Controlled-Language Checker Turned into an Accessibility Evaluation Tool for Image Text Alternatives](https://doi.org/10.1145/2745555.2746676). V\'azquez, Silvia Rodr\'guez and Lehmann, Sabine, Proc. Int. Web All Conf. (W4A), 2015.
236. [Leveraging Large Language Models for Alt-Text Evaluation in E-Commerce: A Data-Driven Study](https://doi.org/10.1145/3811427.3811431). Leonardi, Nicola et al., Proc. Int. Conf. Adv. Vis. Interfaces (AVI), 2026.
237. [Beyond LLMs: Small Multimodal Models for Semantic Accessibility Validation of Alternative Texts](https://doi.org/10.1145/3797867.3829029). Leonardi, Nicola et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
238. [What's in an ALT Tag? Exploring Caption Content Priorities Through Collaborative Captioning](https://doi.org/10.1145/3507659). Muehlbradt, Annika and Kane, Shaun K., ACM Trans. Accessible Comput, 2022.
239. [Translating Blind and Low-Vision Users' Feedback into Domain-Specific Criteria for AI-Generated Alt Text: Evidence from E-Commerce](https://doi.org/10.1145/3797867.3828985). Song, Hyungwoo et al., Proc. Int. ACM SIGACCESS Conf. Comput. Accessibility (ASSETS), 2026.
240. [How Accessible Is My Visualization? Evaluating Visualization Accessibility with Chartability](https://doi.org/10.1111/cgf.14522). Elavsky, Frank et al., Comput. Graph. Forum, 2022.
241. [Pix2Struct: Screenshot Parsing as Pretraining for Visual Language Understanding](https://arxiv.org/abs/2210.03347). Lee, Kenton et al., Proc. Int. Conf. Mach. Learn. (ICML), 2023. [[Code](https://github.com/google-research/pix2struct)]
242. [ChartLlama: A Multimodal LLM for Chart Understanding and Generation](https://arxiv.org/abs/2311.16483). Han, Yucheng et al., arXiv preprint arXiv:2311.16483, 2023. [[Code](https://github.com/tingxueronghua/ChartLlama-code)]
243. [ChartAssistant: A Universal Chart Multimodal Language Model via Chart-to-Table Pre-Training and Multitask Instruction Tuning](https://doi.org/10.18653/v1/2024.findings-acl.463). Meng, Fanqing et al., Findings Assoc. Comput. Linguistics: ACL, 2024. [[Code](https://github.com/OpenGVLab/ChartAst)]
244. [LLaVA-Med: Training a Large Language-and-Vision Assistant for Biomedicine in One Day](https://scholar.google.com/scholar?q=%22LLaVA-Med%3A%20Training%20a%20Large%20Language-and-Vision%20Assistant%20for%20Biomedicine%20in%20One%20Day%22). Li, Chunyuan et al., Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2023.
245. [Images, Words, and Imagination: Accessible Descriptions to Support Blind and Low Vision Art Exploration and Engagement](https://doi.org/10.3390/jimaging10010026). Doore, Stacy A. et al., J. Imaging, 2024.
246. [Document Layout Analysis with an Enhanced Object Detector](https://scholar.google.com/scholar?q=%22Document%20Layout%20Analysis%20with%20an%20Enhanced%20Object%20Detector%22). Minouei, Mohammad et al., Proc. Int. Conf. Pattern Recognit. Image Anal. (IPRIA), 2021.

[⬆ Back to menu](#menu)

## Contact

For questions about the survey or this repository, please contact **Subrata Pramanik**, [iMeDIA Lab](https://imedia.iiita.ac.in/), Indian Institute of Information Technology Allahabad: [pmm2024003@iiita.ac.in](mailto:pmm2024003@iiita.ac.in).
