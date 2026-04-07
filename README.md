# AI and Cloud Computing in Business Systems

## A Hybrid Model for Enhancing Enterprise Resource Planning

[![IEEE Paper](https://img.shields.io/badge/IEEE-Published%202025-17395c)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Conference](https://img.shields.io/badge/CSITSS-2025-0f766e)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Doc ID](https://img.shields.io/badge/IEEE%20Doc-11295090-b7791f)](https://ieeexplore.ieee.org/abstract/document/11295090)
[![Portal](https://img.shields.io/badge/Research%20Portal-GitHub%20Pages%20Ready-177e89)](https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/)
[![Video](https://img.shields.io/badge/YouTube-Research%20Overview-b5525c)](https://youtu.be/uNHUZU78gS4)

This repository packages the published IEEE research artifact for:

> **AI and Cloud Computing in Business Systems: A Hybrid Model for Enhancing Enterprise Resource Planning**

The repo now includes:

- a GitHub Pages research portal in [`docs/`](./docs)
- a protected Accepted Manuscript section and secure download gate
- machine-readable research data in [`data/`](./data)
- citation metadata in [`CITATION.cff`](./CITATION.cff) and [`citations/`](./citations)
- reproducible asset-generation scripts in [`scripts/`](./scripts)

## Live Research Portal

- Main portal: <https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/>
- HTML report: <https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/report.html>
- Implementation guide: <https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/implementation.html>
- Poster view: <https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/poster.html>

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
| IEEE document | 11295090 |

> Note:
> Public-facing metadata in this repository follows the IEEE indexing record.
> The archived LaTeX source bundle retains an older first-page conference header from an earlier template, so citation files and website metadata are normalized to the official publication listing.

## Accepted Manuscript

The website now includes an **Accepted Manuscript** section in the same style as the follow-up project and exposes the manuscript through encrypted archives:

- `docs/assets/papers/AI-Cloud-ERP-Accepted-Manuscript-Encrypted.zip`
- `docs/assets/papers/AI-Cloud-ERP-Accepted-Manuscript-LaTeX-Source-Encrypted.zip`

The public portal keeps the figures, metrics, report, poster, and implementation guide openly readable while protecting the manuscript downloads behind the secure gate.

## Document Protection Policy

Public website distribution follows the same protected-access flow used in the follow-up project:

1. Follow GitHub profile: <https://github.com/ANIS151993>
2. Subscribe to the overview video/channel: <https://youtu.be/uNHUZU78gS4>
3. Send password request to: `engr.aanis@gmail.com`
4. Enter the password in the website gate before download

## Lead Author and Profiles

**Md Anisur Rahman Chowdhury** is now highlighted throughout the portal, footer, and profile sections.

- LinkedIn: <https://linkedin.com/in/md-anisur-rahman-chowdhury-15862420a>
- GitHub: <https://github.com/ANIS151993>
- Google Scholar: <https://scholar.google.com/citations?user=NQyywPoAAAAJ>
- Portfolio: <https://marcbd.site>
- ResearchGate: <https://researchgate.net/profile/Md-Anisur-Rahman-Chowdhury>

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
|       |-- data/
|       |-- images/
|       `-- papers/                # encrypted manuscript archives for the public site
|-- paper/
|   |-- erp-hybrid-model-paper.pdf
|   `-- source/                    # repository working directory for source refresh
|-- scripts/
|   |-- check-js.sh
|   |-- generate_visualizations.py
|   `-- refresh_assets.sh
`-- AI_and_Cloud_Computing_in_Business_Systems__A_Hybrid_Model_for_Enhancing_Enterprise_Resource_Planning/
```

## Refresh The Public Artifact

Run:

```bash
bash scripts/refresh_assets.sh
```

Optional JavaScript syntax check:

```bash
bash scripts/check-js.sh
```

Optional archive regeneration for the protected website downloads:

```bash
MANUSCRIPT_ARCHIVE_PASSWORD='your-password-here' bash scripts/refresh_assets.sh
```

If the environment variable is omitted, the research data and image assets are refreshed but the existing encrypted manuscript archives are left untouched.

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

## Copyright

Copyright © 2026 Md Anisur Rahman Chowdhury. All rights reserved.
