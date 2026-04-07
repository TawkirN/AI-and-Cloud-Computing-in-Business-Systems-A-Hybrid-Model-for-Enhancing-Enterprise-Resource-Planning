# AI and Cloud Computing in Business Systems

## A Hybrid Model for Enhancing Enterprise Resource Planning

[![IEEE Paper](https://img.shields.io/badge/IEEE-Published%202025-17395c)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Conference](https://img.shields.io/badge/CSITSS-2025-0f766e)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Doc ID](https://img.shields.io/badge/IEEE%20Doc-11295090-b7791f)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Portal](https://img.shields.io/badge/Research%20Portal-GitHub%20Pages%20Ready-177e89)](https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/)
[![Video](https://img.shields.io/badge/YouTube-Research%20Overview-b5525c)](https://youtu.be/uNHUZU78gS4)

This repository packages the published IEEE research artifact for:

> **AI and Cloud Computing in Business Systems: A Hybrid Model for Enhancing Enterprise Resource Planning**

The repo has been rebuilt around the actual paper bundle so it now includes:

- a polished GitHub Pages research portal in [`docs/`](./docs)
- a graph-rich README with publication-aligned visuals
- curated paper and source directories in [`paper/`](./paper)
- machine-readable research data exports in [`data/`](./data)
- citation metadata in [`CITATION.cff`](./CITATION.cff) and [`citations/`](./citations)
- reproducible asset-generation scripts in [`scripts/`](./scripts)

## Live Research Portal

- Main portal: [`docs/index.html`](./docs/index.html)
- HTML report: [`docs/report.html`](./docs/report.html)
- Implementation guide: [`docs/implementation.html`](./docs/implementation.html)
- Poster view: [`docs/poster.html`](./docs/poster.html)
- Expected GitHub Pages URL after enabling Pages:
  `https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/`

## Research Snapshot

| Item | Detail |
|---|---|
| Publication venue | 2025 9th International Conference on Computational System and Information Technology for Sustainable Solutions (CSITSS) |
| Publication date | November 20, 2025 |
| Core model | BiLSTM-Attention |
| Best reported accuracy | 91.2% |
| Precision / Recall / F1 | 89.5% / 90.8% / 90.1% |
| Strongest baseline | Random Forest at 85.3% accuracy |
| Highest attention module | Module_5 at 0.17 |
| Cloud framing | Dynamic allocation, fault tolerance, and microservice-style ERP integration |

> Note:
> Public-facing metadata in this repository follows the IEEE indexing record.
> The archived LaTeX source bundle retains an older first-page header from an earlier template, so citation files are normalized to the official publication listing.

## Visual Preview

<table>
  <tr>
    <td width="50%">
      <img src="docs/assets/images/methodology-workflow.png" alt="Methodology workflow for the ERP hybrid model." />
    </td>
    <td width="50%">
      <img src="docs/assets/images/bilstm-attention-architecture.png" alt="BiLSTM-Attention architecture diagram." />
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="docs/assets/images/cloud-erp-architecture.png" alt="Cloud ERP architecture diagram." />
    </td>
    <td width="50%">
      <img src="docs/assets/images/attention-score-paper.png" alt="Attention score chart from the paper." />
    </td>
  </tr>
</table>

## Abstract Summary

The paper addresses a central ERP modernization problem: traditional systems are operationally important but often struggle with flexibility, real-time intelligence, and scalable module-level decision support. The proposed solution combines deep learning and cloud computing by using a BiLSTM-Attention model to learn ERP module relationships while framing the model for cloud-native enterprise use cases such as risk-aware orchestration, dynamic allocation, and intelligent analytics.

Experimentally, the proposed architecture outperforms logistic regression, random forest, support vector machine, and GRU baselines on the ERP dependency task. The attention mechanism also surfaces which ERP modules are most influential in prediction, improving interpretability for system managers and developers.

## Key Contributions

- Introduces a BiLSTM-Attention model for ERP module dependency prediction.
- Connects AI inference with cloud-aware ERP service design rather than treating prediction in isolation.
- Preserves module-level interpretability through attention scores.
- Repackages the research into a public-facing portal, report, implementation guide, poster page, and reproducible visualization assets.

## Results At A Glance

```mermaid
xychart-beta
    title "Accuracy Comparison (%)"
    x-axis [LR, RF, SVM, GRU, BiLSTM-Attention]
    y-axis "Accuracy" 78 --> 92
    bar [82.7, 85.3, 79.4, 83.2, 91.2]
```

```mermaid
pie showData
    title Attention Share by ERP Module
    "Module_1" : 0.07
    "Module_2" : 0.09
    "Module_3" : 0.05
    "Module_4" : 0.13
    "Module_5" : 0.17
    "Module_6" : 0.11
    "Module_7" : 0.04
    "Module_8" : 0.12
    "Module_9" : 0.10
    "Module_10" : 0.12
```

## Visualization Gallery

<table>
  <tr>
    <td width="33%">
      <img src="docs/assets/images/attention-distplot.svg" alt="DistPlot of ERP module attention scores." />
      <p><strong>DistPlot</strong><br>Exact distribution of the 10 reported attention scores.</p>
    </td>
    <td width="33%">
      <img src="docs/assets/images/attention-pie.svg" alt="Pie chart of attention scores." />
      <p><strong>Pie Chart</strong><br>Exact module attention share from the paper table.</p>
    </td>
    <td width="33%">
      <img src="docs/assets/images/model-family-violin.svg" alt="Violin plot of model-family metric distributions." />
      <p><strong>ViolinPlot</strong><br>Small-sample family distributions built from the reported metrics.</p>
    </td>
  </tr>
  <tr>
    <td width="33%">
      <img src="docs/assets/images/performance-heatmap.svg" alt="Heatmap of model performance metrics." />
      <p><strong>HeatMap</strong><br>Matrix view of the exact baseline comparison table.</p>
    </td>
    <td width="33%">
      <img src="docs/assets/images/metrics-pairplot.svg" alt="Pairplot of published metrics." />
      <p><strong>PairPlot</strong><br>Scatter matrix for precision, recall, F1-score, and accuracy.</p>
    </td>
    <td width="33%">
      <img src="docs/assets/images/precision-recall-jointplot.svg" alt="Joint plot of precision and recall." />
      <p><strong>JointPlot</strong><br>Precision-recall relationship across the published models.</p>
    </td>
  </tr>
</table>

## Repository Structure

```text
.
|-- CITATION.cff
|-- DEPLOYMENT.md
|-- LICENSE
|-- README.md
|-- citations/
|   |-- README.md
|   `-- erp-hybrid-model.bib
|-- data/
|   |-- README.md
|   |-- attention_scores.csv
|   |-- baseline_metrics.csv
|   |-- hyperparameters.csv
|   |-- reconstructed_training_curves.csv
|   `-- research_data.json
|-- docs/
|   |-- .nojekyll
|   |-- implementation.html
|   |-- index.html
|   |-- poster.html
|   |-- report.html
|   |-- script.js
|   |-- styles.css
|   `-- assets/
|-- paper/
|   |-- erp-hybrid-model-paper.pdf
|   `-- source/
|-- scripts/
|   |-- check-js.sh
|   |-- generate_visualizations.py
|   `-- refresh_assets.sh
`-- AI_and_Cloud_Computing_in_Business_Systems__A_Hybrid_Model_for_Enhancing_Enterprise_Resource_Planning/
```

## Data Fidelity

The repository explicitly separates:

- **Exact paper exports**
  - baseline performance metrics
  - attention scores
  - hyperparameters
- **Reconstructed support data**
  - epoch-level training accuracy and loss traces used for the interactive portal

The reconstructed curves are derived from the published figures because the local source bundle does not include raw per-epoch logs.

## How To Refresh The Public Artifact

Run:

```bash
bash scripts/refresh_assets.sh
```

Optional JavaScript syntax check:

```bash
bash scripts/check-js.sh
```

GitHub Pages deployment instructions are documented in [`DEPLOYMENT.md`](./DEPLOYMENT.md).

## Citation

```bibtex
@inproceedings{chowdhury2025erpcloudai,
  author    = {Md Anisur Rahman Chowdhury and Khandakar Rabbi Ahmed and Kefei Wang and Sabrina Mohona and Shahriar Alam Robin and Shah Tawkir Nesar},
  title     = {AI and Cloud Computing in Business Systems: A Hybrid Model for Enhancing Enterprise Resource Planning},
  booktitle = {2025 9th International Conference on Computational System and Information Technology for Sustainable Solutions (CSITSS)},
  pages     = {1--6},
  year      = {2025},
  url       = {https://ieeexplore.ieee.org/abstract/document/11295090},
  note      = {IEEE Xplore document 11295090}
}
```

## Author and Research Links

- IEEE record: <https://ieeexplore.ieee.org/abstract/document/11295090>
- Google Scholar entry: <https://scholar.google.com/citations?view_op=view_citation&hl=en&user=NQyywPoAAAAJ&citation_for_view=NQyywPoAAAAJ:iH-uZ7U-co4C>
- GitHub profile: <https://github.com/ANIS151993>
- Research overview video: <https://youtu.be/uNHUZU78gS4>
