#!/usr/bin/env python3
"""Generate research data exports and publication-aligned visual assets.

The repository only includes the published paper bundle, its figures, and the
LaTeX source. This script turns those materials into a cleaner public-facing
artifact set:

- exact table exports for model metrics and attention scores
- reconstructed training-curve CSV/JSON derived from the published figures
- GitHub Pages image assets and downloadable paper files
- SVG visualizations for README and website sections

No external Python packages are required.
"""

from __future__ import annotations

import csv
import json
import math
import os
import shutil
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = ROOT / (
    "AI_and_Cloud_Computing_in_Business_Systems__A_Hybrid_Model_for_Enhancing_Enterprise_"
    "Resource_Planning"
)
FIG_ROOT = SOURCE_ROOT / "Fig"

DATA_DIR = ROOT / "data"
DOCS_DATA_DIR = ROOT / "docs" / "assets" / "data"
DOCS_IMAGE_DIR = ROOT / "docs" / "assets" / "images"
DOCS_PAPER_DIR = ROOT / "docs" / "assets" / "paper"
DOCS_PROTECTED_PAPER_DIR = ROOT / "docs" / "assets" / "papers"
PAPER_DIR = ROOT / "paper"
PAPER_SOURCE_DIR = PAPER_DIR / "source"
PAPER_SOURCE_FIG_DIR = PAPER_SOURCE_DIR / "Fig"
ARCHIVE_PASSWORD_ENV = "MANUSCRIPT_ARCHIVE_PASSWORD"

WARM_BG = "#f4efe5"
PANEL = "#ffffff"
INK = "#112534"
MUTED = "#5f7284"
LINE = "#d6cfbf"
NAVY = "#103b5d"
TEAL = "#177e89"
EMERALD = "#2a9d8f"
AMBER = "#d97706"
GOLD = "#b7791f"
CORAL = "#c26a3d"
SLATE = "#5b6776"
PLUM = "#7c5f99"
ROSE = "#b5525c"

MODEL_COLORS = {
    "Logistic Regression": "#5078a0",
    "Random Forest": "#0f766e",
    "Support Vector Machine": "#b5525c",
    "Gated Recurrent Unit": "#d97706",
    "BiLSTM-Attention": "#17395c",
}

FAMILY_COLORS = {
    "Traditional ML": "#5f7fa8",
    "Sequence DL": "#c26a3d",
    "Proposed": "#17395c",
}

BASELINE_METRICS = [
    {
        "model": "Logistic Regression",
        "family": "Traditional ML",
        "precision": 84.0,
        "recall": 79.5,
        "f1_score": 81.7,
        "accuracy": 82.7,
    },
    {
        "model": "Random Forest",
        "family": "Traditional ML",
        "precision": 87.5,
        "recall": 83.0,
        "f1_score": 85.2,
        "accuracy": 85.3,
    },
    {
        "model": "Support Vector Machine",
        "family": "Traditional ML",
        "precision": 80.2,
        "recall": 77.0,
        "f1_score": 78.6,
        "accuracy": 79.4,
    },
    {
        "model": "Gated Recurrent Unit",
        "family": "Sequence DL",
        "precision": 85.0,
        "recall": 86.5,
        "f1_score": 85.7,
        "accuracy": 83.2,
    },
    {
        "model": "BiLSTM-Attention",
        "family": "Proposed",
        "precision": 89.5,
        "recall": 90.8,
        "f1_score": 90.1,
        "accuracy": 91.2,
    },
]

ATTENTION_SCORES = [
    {
        "module": "Module_1",
        "attention_score": 0.07,
        "interpretation": "Low importance; likely non-critical table",
    },
    {
        "module": "Module_2",
        "attention_score": 0.09,
        "interpretation": "Moderate relevance",
    },
    {
        "module": "Module_3",
        "attention_score": 0.05,
        "interpretation": "Minimal impact",
    },
    {
        "module": "Module_4",
        "attention_score": 0.13,
        "interpretation": "High dependency weight",
    },
    {
        "module": "Module_5",
        "attention_score": 0.17,
        "interpretation": "Most influential; likely a central or shared table",
    },
    {
        "module": "Module_6",
        "attention_score": 0.11,
        "interpretation": "Strong contextual role",
    },
    {
        "module": "Module_7",
        "attention_score": 0.04,
        "interpretation": "Negligible attention; possibly isolated module",
    },
    {
        "module": "Module_8",
        "attention_score": 0.12,
        "interpretation": "Important secondary dependency",
    },
    {
        "module": "Module_9",
        "attention_score": 0.10,
        "interpretation": "Supportive of prediction context",
    },
    {
        "module": "Module_10",
        "attention_score": 0.12,
        "interpretation": "High final-context relevance",
    },
]

HYPERPARAMETERS = [
    ("Embedding Dimension", "128"),
    ("LSTM Hidden Size", "128"),
    ("Attention Vector Size", "64"),
    ("Dropout Rate", "0.3"),
    ("Learning Rate", "0.001"),
    ("Optimizer", "Adam"),
    ("Epochs", "50"),
    ("Batch Size", "32"),
    ("Loss Function", "Categorical Crossentropy"),
]

TRAINING_CURVES = [
    {
        "epoch": 1,
        "training_accuracy": 82.7,
        "validation_accuracy": 80.3,
        "training_loss": 0.79,
        "validation_loss": 0.86,
    },
    {
        "epoch": 2,
        "training_accuracy": 82.8,
        "validation_accuracy": 80.0,
        "training_loss": 0.77,
        "validation_loss": 0.87,
    },
    {
        "epoch": 3,
        "training_accuracy": 82.8,
        "validation_accuracy": 81.2,
        "training_loss": 0.78,
        "validation_loss": 0.84,
    },
    {
        "epoch": 4,
        "training_accuracy": 83.0,
        "validation_accuracy": 79.3,
        "training_loss": 0.76,
        "validation_loss": 0.84,
    },
    {
        "epoch": 5,
        "training_accuracy": 84.1,
        "validation_accuracy": 81.4,
        "training_loss": 0.75,
        "validation_loss": 0.83,
    },
    {
        "epoch": 6,
        "training_accuracy": 83.8,
        "validation_accuracy": 81.2,
        "training_loss": 0.72,
        "validation_loss": 0.82,
    },
    {
        "epoch": 7,
        "training_accuracy": 84.0,
        "validation_accuracy": 82.0,
        "training_loss": 0.74,
        "validation_loss": 0.81,
    },
    {
        "epoch": 8,
        "training_accuracy": 85.1,
        "validation_accuracy": 81.8,
        "training_loss": 0.65,
        "validation_loss": 0.79,
    },
    {
        "epoch": 9,
        "training_accuracy": 84.8,
        "validation_accuracy": 82.7,
        "training_loss": 0.67,
        "validation_loss": 0.81,
    },
    {
        "epoch": 10,
        "training_accuracy": 84.7,
        "validation_accuracy": 82.4,
        "training_loss": 0.66,
        "validation_loss": 0.76,
    },
    {
        "epoch": 11,
        "training_accuracy": 84.8,
        "validation_accuracy": 82.5,
        "training_loss": 0.64,
        "validation_loss": 0.78,
    },
    {
        "epoch": 12,
        "training_accuracy": 83.9,
        "validation_accuracy": 81.9,
        "training_loss": 0.65,
        "validation_loss": 0.75,
    },
    {
        "epoch": 13,
        "training_accuracy": 85.8,
        "validation_accuracy": 83.2,
        "training_loss": 0.60,
        "validation_loss": 0.74,
    },
    {
        "epoch": 14,
        "training_accuracy": 86.0,
        "validation_accuracy": 83.1,
        "training_loss": 0.62,
        "validation_loss": 0.73,
    },
    {
        "epoch": 15,
        "training_accuracy": 86.3,
        "validation_accuracy": 83.5,
        "training_loss": 0.59,
        "validation_loss": 0.71,
    },
    {
        "epoch": 16,
        "training_accuracy": 85.2,
        "validation_accuracy": 83.8,
        "training_loss": 0.58,
        "validation_loss": 0.74,
    },
    {
        "epoch": 17,
        "training_accuracy": 87.0,
        "validation_accuracy": 84.1,
        "training_loss": 0.57,
        "validation_loss": 0.74,
    },
    {
        "epoch": 18,
        "training_accuracy": 87.9,
        "validation_accuracy": 84.5,
        "training_loss": 0.56,
        "validation_loss": 0.70,
    },
    {
        "epoch": 19,
        "training_accuracy": 87.2,
        "validation_accuracy": 84.8,
        "training_loss": 0.56,
        "validation_loss": 0.68,
    },
    {
        "epoch": 20,
        "training_accuracy": 87.8,
        "validation_accuracy": 84.9,
        "training_loss": 0.55,
        "validation_loss": 0.66,
    },
    {
        "epoch": 21,
        "training_accuracy": 87.9,
        "validation_accuracy": 85.1,
        "training_loss": 0.55,
        "validation_loss": 0.67,
    },
    {
        "epoch": 22,
        "training_accuracy": 87.6,
        "validation_accuracy": 84.8,
        "training_loss": 0.55,
        "validation_loss": 0.66,
    },
    {
        "epoch": 23,
        "training_accuracy": 87.6,
        "validation_accuracy": 85.0,
        "training_loss": 0.50,
        "validation_loss": 0.65,
    },
    {
        "epoch": 24,
        "training_accuracy": 88.2,
        "validation_accuracy": 86.4,
        "training_loss": 0.47,
        "validation_loss": 0.68,
    },
    {
        "epoch": 25,
        "training_accuracy": 89.5,
        "validation_accuracy": 85.2,
        "training_loss": 0.47,
        "validation_loss": 0.62,
    },
    {
        "epoch": 26,
        "training_accuracy": 89.2,
        "validation_accuracy": 86.4,
        "training_loss": 0.46,
        "validation_loss": 0.64,
    },
    {
        "epoch": 27,
        "training_accuracy": 89.7,
        "validation_accuracy": 85.6,
        "training_loss": 0.46,
        "validation_loss": 0.61,
    },
    {
        "epoch": 28,
        "training_accuracy": 89.4,
        "validation_accuracy": 85.9,
        "training_loss": 0.45,
        "validation_loss": 0.59,
    },
    {
        "epoch": 29,
        "training_accuracy": 89.3,
        "validation_accuracy": 86.6,
        "training_loss": 0.41,
        "validation_loss": 0.58,
    },
    {
        "epoch": 30,
        "training_accuracy": 90.6,
        "validation_accuracy": 87.2,
        "training_loss": 0.44,
        "validation_loss": 0.56,
    },
    {
        "epoch": 31,
        "training_accuracy": 90.7,
        "validation_accuracy": 86.7,
        "training_loss": 0.43,
        "validation_loss": 0.55,
    },
    {
        "epoch": 32,
        "training_accuracy": 89.8,
        "validation_accuracy": 87.8,
        "training_loss": 0.39,
        "validation_loss": 0.55,
    },
    {
        "epoch": 33,
        "training_accuracy": 91.7,
        "validation_accuracy": 87.5,
        "training_loss": 0.33,
        "validation_loss": 0.54,
    },
    {
        "epoch": 34,
        "training_accuracy": 91.8,
        "validation_accuracy": 88.0,
        "training_loss": 0.40,
        "validation_loss": 0.51,
    },
    {
        "epoch": 35,
        "training_accuracy": 91.0,
        "validation_accuracy": 87.7,
        "training_loss": 0.34,
        "validation_loss": 0.50,
    },
    {
        "epoch": 36,
        "training_accuracy": 91.6,
        "validation_accuracy": 88.1,
        "training_loss": 0.37,
        "validation_loss": 0.50,
    },
    {
        "epoch": 37,
        "training_accuracy": 91.4,
        "validation_accuracy": 87.8,
        "training_loss": 0.33,
        "validation_loss": 0.47,
    },
    {
        "epoch": 38,
        "training_accuracy": 91.0,
        "validation_accuracy": 87.9,
        "training_loss": 0.32,
        "validation_loss": 0.48,
    },
    {
        "epoch": 39,
        "training_accuracy": 92.6,
        "validation_accuracy": 88.4,
        "training_loss": 0.29,
        "validation_loss": 0.47,
    },
    {
        "epoch": 40,
        "training_accuracy": 93.2,
        "validation_accuracy": 88.2,
        "training_loss": 0.33,
        "validation_loss": 0.48,
    },
    {
        "epoch": 41,
        "training_accuracy": 93.6,
        "validation_accuracy": 88.1,
        "training_loss": 0.36,
        "validation_loss": 0.43,
    },
    {
        "epoch": 42,
        "training_accuracy": 92.5,
        "validation_accuracy": 89.5,
        "training_loss": 0.34,
        "validation_loss": 0.46,
    },
    {
        "epoch": 43,
        "training_accuracy": 92.6,
        "validation_accuracy": 89.9,
        "training_loss": 0.32,
        "validation_loss": 0.41,
    },
    {
        "epoch": 44,
        "training_accuracy": 93.7,
        "validation_accuracy": 89.6,
        "training_loss": 0.28,
        "validation_loss": 0.39,
    },
    {
        "epoch": 45,
        "training_accuracy": 93.7,
        "validation_accuracy": 90.2,
        "training_loss": 0.25,
        "validation_loss": 0.40,
    },
    {
        "epoch": 46,
        "training_accuracy": 93.4,
        "validation_accuracy": 90.1,
        "training_loss": 0.24,
        "validation_loss": 0.37,
    },
    {
        "epoch": 47,
        "training_accuracy": 94.6,
        "validation_accuracy": 89.2,
        "training_loss": 0.24,
        "validation_loss": 0.38,
    },
    {
        "epoch": 48,
        "training_accuracy": 93.7,
        "validation_accuracy": 90.1,
        "training_loss": 0.23,
        "validation_loss": 0.41,
    },
    {
        "epoch": 49,
        "training_accuracy": 95.0,
        "validation_accuracy": 90.7,
        "training_loss": 0.22,
        "validation_loss": 0.37,
    },
    {
        "epoch": 50,
        "training_accuracy": 95.5,
        "validation_accuracy": 91.4,
        "training_loss": 0.21,
        "validation_loss": 0.35,
    },
]

RESEARCH_METADATA = {
    "title": "AI and Cloud Computing in Business Systems: A Hybrid Model for Enhancing Enterprise Resource Planning",
    "short_title": "AI + Cloud ERP Hybrid Model",
    "authors": [
        "Md Anisur Rahman Chowdhury",
        "Khandakar Rabbi Ahmed",
        "Kefei Wang",
        "Sabrina Mohona",
        "Shahriar Alam Robin",
        "Shah Tawkir Nesar",
    ],
    "publication": {
        "venue": "2025 9th International Conference on Computational System and Information Technology for Sustainable Solutions (CSITSS)",
        "year": 2025,
        "publication_date": "2025-11-20",
        "pages": "1-6",
        "ieee_xplore_url": "https://ieeexplore.ieee.org/abstract/document/11295090",
        "google_scholar_url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=NQyywPoAAAAJ&citation_for_view=NQyywPoAAAAJ:iH-uZ7U-co4C",
        "youtube_url": "https://youtu.be/uNHUZU78gS4",
        "ieee_document_id": "11295090",
        "metadata_note": (
            "Conference and publication metadata are aligned to the external IEEE indexing record. "
            "The LaTeX source bundle includes a stale first-page header from an earlier template."
        ),
        "metadata_sources": [
            "User-supplied publication record in prompt.md",
            "J-GLOBAL index listing for the paper title and IEEE document record",
        ],
    },
    "problem": (
        "Traditional ERP systems struggle with flexibility, real-time insight, and scalable decision support "
        "when inter-module dependencies become complex."
    ),
    "objective": (
        "Use a hybrid BiLSTM-Attention model with cloud-aware integration concepts to predict ERP module "
        "relationships and support modular optimization."
    ),
    "ai_component": "BiLSTM sequence modeling plus attention-based contextual weighting for ERP module dependency prediction.",
    "cloud_component": (
        "Cloud-native integration pathway for dynamic resource allocation, fault tolerance, autoscaling, and "
        "microservice-oriented inference."
    ),
    "erp_relevance": (
        "The method targets load balancing, intelligent decision support, risk management, and module-level "
        "optimization in enterprise business systems."
    ),
    "results_summary": (
        "The proposed model reached 91.2% accuracy, 89.5% precision, 90.8% recall, and 90.1% F1-score, "
        "outperforming logistic regression, random forest, SVM, and GRU baselines."
    ),
    "limitations": (
        "The paper reports conceptual cloud integration and experimental validation, but not a live deployment. "
        "Exact raw training logs and the original ERP dataset are not included in the repository."
    ),
}


def ensure_dirs() -> None:
    for directory in [
        DATA_DIR,
        DOCS_DATA_DIR,
        DOCS_IMAGE_DIR,
        DOCS_PAPER_DIR,
        DOCS_PROTECTED_PAPER_DIR,
        PAPER_DIR,
        PAPER_SOURCE_DIR,
        PAPER_SOURCE_FIG_DIR,
    ]:
        directory.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: object) -> None:
    write_text(path, json.dumps(payload, indent=2) + "\n")


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def remove_docs_plaintext_paper() -> None:
    paper_copy = DOCS_PAPER_DIR / "erp-hybrid-model-paper.pdf"
    if paper_copy.exists():
        paper_copy.unlink()


def build_encrypted_archives() -> None:
    password = os.environ.get(ARCHIVE_PASSWORD_ENV, "").strip()
    if not password:
        return

    zip_bin = shutil.which("zip")
    if not zip_bin:
        raise RuntimeError(f"`zip` is required when {ARCHIVE_PASSWORD_ENV} is set")

    pdf_archive = DOCS_PROTECTED_PAPER_DIR / "AI-Cloud-ERP-Accepted-Manuscript-Encrypted.zip"
    source_archive = DOCS_PROTECTED_PAPER_DIR / "AI-Cloud-ERP-Accepted-Manuscript-LaTeX-Source-Encrypted.zip"
    pdf_archive.unlink(missing_ok=True)
    source_archive.unlink(missing_ok=True)

    subprocess.run(
        [zip_bin, "-j", "-q", "-P", password, str(pdf_archive), "erp-hybrid-model-paper.pdf"],
        check=True,
        cwd=PAPER_DIR,
    )
    subprocess.run(
        [zip_bin, "-r", "-q", "-P", password, str(source_archive), "source"],
        check=True,
        cwd=PAPER_DIR,
    )


def format_num(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}"


def lerp(value: float, src_min: float, src_max: float, dst_min: float, dst_max: float) -> float:
    if src_max == src_min:
        return dst_min
    ratio = (value - src_min) / (src_max - src_min)
    return dst_min + ratio * (dst_max - dst_min)


def hist_counts(values: list[float], bins: int) -> tuple[list[float], list[int]]:
    low = min(values)
    high = max(values)
    if high == low:
        high += 1.0
    step = (high - low) / bins
    edges = [low + step * idx for idx in range(bins + 1)]
    counts = [0 for _ in range(bins)]
    for value in values:
        index = min(int((value - low) / step), bins - 1)
        counts[index] += 1
    return edges, counts


def gaussian_density(points: list[float], samples: list[float], bandwidth: float) -> list[float]:
    scale = bandwidth * math.sqrt(2 * math.pi) * len(samples)
    densities = []
    for point in points:
        total = 0.0
        for sample in samples:
            z = (point - sample) / bandwidth
            total += math.exp(-0.5 * z * z)
        densities.append(total / scale)
    return densities


def svg_shell(width: int, height: int, inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">{inner}</svg>\n'
    )


def svg_header(width: int, height: int, title: str, subtitle: str, footer: str) -> str:
    return f"""
<defs>
  <linearGradient id="panelGlow" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#ffffff" />
    <stop offset="100%" stop-color="#f0ebe1" />
  </linearGradient>
</defs>
<rect width="{width}" height="{height}" fill="{WARM_BG}" rx="28" ry="28" />
<rect x="18" y="18" width="{width - 36}" height="{height - 36}" fill="url(#panelGlow)" stroke="{LINE}" stroke-width="1.5" rx="24" ry="24" />
<text x="40" y="58" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="28" font-weight="700">{escape(title)}</text>
<text x="40" y="86" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(subtitle)}</text>
<text x="40" y="{height - 22}" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="12">{escape(footer)}</text>
"""


def wrap_text(text: str, limit: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if len(candidate) <= limit:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render_legend(items: list[tuple[str, str]], start_x: int, start_y: int, line_height: int = 24) -> str:
    parts = []
    for idx, (label, color) in enumerate(items):
        y = start_y + idx * line_height
        parts.append(
            f'<rect x="{start_x}" y="{y - 11}" width="14" height="14" rx="3" ry="3" fill="{color}" />'
            f'<text x="{start_x + 22}" y="{y}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="13">{escape(label)}</text>'
        )
    return "".join(parts)


def generate_baseline_metrics_csv() -> None:
    write_csv(
        DATA_DIR / "baseline_metrics.csv",
        ["model", "family", "precision", "recall", "f1_score", "accuracy"],
        BASELINE_METRICS,
    )


def generate_attention_csv() -> None:
    write_csv(
        DATA_DIR / "attention_scores.csv",
        ["module", "attention_score", "interpretation"],
        ATTENTION_SCORES,
    )


def generate_training_curve_csv() -> None:
    write_csv(
        DATA_DIR / "reconstructed_training_curves.csv",
        ["epoch", "training_accuracy", "validation_accuracy", "training_loss", "validation_loss"],
        TRAINING_CURVES,
    )


def generate_hyperparameters_csv() -> None:
    rows = [{"parameter": key, "value": value} for key, value in HYPERPARAMETERS]
    write_csv(DATA_DIR / "hyperparameters.csv", ["parameter", "value"], rows)


def generate_json_exports() -> None:
    payload = {
        "metadata": RESEARCH_METADATA,
        "baseline_metrics": BASELINE_METRICS,
        "attention_scores": ATTENTION_SCORES,
        "hyperparameters": [{"parameter": key, "value": value} for key, value in HYPERPARAMETERS],
        "training_curves": {
            "series_note": (
                "Epoch-level training series are visual reconstructions from the published paper figures "
                "because raw per-epoch logs are not included in the repository bundle."
            ),
            "data": TRAINING_CURVES,
        },
    }
    write_json(DATA_DIR / "research_data.json", payload)
    write_json(DOCS_DATA_DIR / "research_data.json", payload)


def archive_paper_assets() -> None:
    copy_file(
        SOURCE_ROOT
        / "AI_and_Cloud_Computing_in_Business_Systems__A_Hybrid_Model_for_Enhancing_Enterprise_Resource_Planning.pdf",
        PAPER_DIR / "erp-hybrid-model-paper.pdf",
    )
    copy_file(SOURCE_ROOT / "main.tex", PAPER_SOURCE_DIR / "main.tex")
    copy_file(SOURCE_ROOT / "Bibliography.bib", PAPER_SOURCE_DIR / "Bibliography.bib")
    copy_file(SOURCE_ROOT / "IEEEtran.cls", PAPER_SOURCE_DIR / "IEEEtran.cls")
    for figure in FIG_ROOT.glob("*"):
        if figure.is_file() and ":Zone.Identifier" not in figure.name:
            copy_file(figure, PAPER_SOURCE_FIG_DIR / figure.name)
    remove_docs_plaintext_paper()
    build_encrypted_archives()


def maybe_convert_pdf(src: Path, dst: Path) -> None:
    try:
        subprocess.run(
            ["mutool", "draw", "-r", "144", "-o", str(dst), str(src)],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except Exception:
        pass


def stage_docs_assets() -> None:
    copies = {
        "Picture1.png": "training-accuracy-paper.png",
        "Picture2.png": "training-loss-paper.png",
        "score.png": "attention-score-paper.png",
        "Untitled Diagram.drawio.png": "cloud-erp-architecture.png",
        "mhr.png": "cloud-erp-architecture-alt.png",
    }
    for source_name, target_name in copies.items():
        copy_file(FIG_ROOT / source_name, DOCS_IMAGE_DIR / target_name)

    maybe_convert_pdf(FIG_ROOT / "methodology.pdf", DOCS_IMAGE_DIR / "methodology-workflow.png")
    maybe_convert_pdf(FIG_ROOT / "BA.pdf", DOCS_IMAGE_DIR / "bilstm-attention-architecture.png")


def render_heatmap() -> str:
    width, height = 1080, 690
    parts = [svg_header(
        width,
        height,
        "HeatMap: Model Performance by Evaluation Metric",
        "Exact values from the published baseline comparison table.",
        "Source: Table 'Baseline Model Performance on ERP Module Dependency Dataset'",
    )]
    chart_x = 250
    chart_y = 160
    cell_w = 150
    cell_h = 78
    metrics = ["precision", "recall", "f1_score", "accuracy"]
    metric_labels = ["Precision", "Recall", "F1-score", "Accuracy"]
    min_val = 77.0
    max_val = 91.2

    parts.append(f'<rect x="{chart_x - 1}" y="{chart_y - 1}" width="{cell_w * 4 + 2}" height="{cell_h * 5 + 2}" fill="#fffdfa" stroke="{LINE}" rx="18" ry="18" />')

    for idx, label in enumerate(metric_labels):
        x = chart_x + idx * cell_w + cell_w / 2
        parts.append(
            f'<text x="{x}" y="{chart_y - 22}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="16" font-weight="700">{label}</text>'
        )

    for row, entry in enumerate(BASELINE_METRICS):
        y = chart_y + row * cell_h
        parts.append(
            f'<text x="{chart_x - 18}" y="{y + 47}" text-anchor="end" fill="{INK}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="16" font-weight="700">{escape(entry["model"])}</text>'
        )
        for col, metric in enumerate(metrics):
            x = chart_x + col * cell_w
            value = float(entry[metric])
            intensity = (value - min_val) / (max_val - min_val)
            r = int(16 + (217 - 16) * intensity)
            g = int(59 + (119 - 59) * intensity)
            b = int(93 + (6 - 93) * intensity)
            fill = f"rgb({r},{g},{b})"
            text_fill = "#ffffff" if intensity > 0.48 else INK
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell_w}" height="{cell_h}" fill="{fill}" stroke="#f6f1e6" stroke-width="2" />'
            )
            parts.append(
                f'<text x="{x + cell_w / 2}" y="{y + 46}" text-anchor="middle" fill="{text_fill}" '
                f'font-family="Arial, Helvetica, sans-serif" font-size="22" font-weight="700">{format_num(value)}</text>'
            )

    legend_x = 860
    legend_y = 205
    parts.append(f'<text x="{legend_x}" y="{legend_y - 22}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Scale</text>')
    for step in range(6):
        y = legend_y + step * 34
        value = min_val + (max_val - min_val) * step / 5
        intensity = step / 5
        r = int(16 + (217 - 16) * intensity)
        g = int(59 + (119 - 59) * intensity)
        b = int(93 + (6 - 93) * intensity)
        parts.append(f'<rect x="{legend_x}" y="{y}" width="26" height="26" fill="rgb({r},{g},{b})" rx="6" ry="6" />')
        parts.append(
            f'<text x="{legend_x + 38}" y="{y + 18}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="14">{format_num(value)}</text>'
        )
    return svg_shell(width, height, "".join(parts))


def arc_path(cx: float, cy: float, radius: float, start_angle: float, end_angle: float) -> str:
    x1 = cx + radius * math.cos(start_angle)
    y1 = cy + radius * math.sin(start_angle)
    x2 = cx + radius * math.cos(end_angle)
    y2 = cy + radius * math.sin(end_angle)
    large_arc = 1 if end_angle - start_angle > math.pi else 0
    return f"M {cx:.2f} {cy:.2f} L {x1:.2f} {y1:.2f} A {radius:.2f} {radius:.2f} 0 {large_arc} 1 {x2:.2f} {y2:.2f} Z"


def render_attention_pie() -> str:
    width, height = 1080, 690
    parts = [svg_header(
        width,
        height,
        "Pie Chart: Attention Share Across ERP Modules",
        "Exact module attention weights from the paper sum to 1.00, enabling a faithful share view.",
        "Source: Table 'Attention Weights and Interpretation of ERP Modules'",
    )]
    cx, cy, radius = 350, 360, 180
    colors = [
        "#5f7fa8",
        "#86b6f2",
        "#b7c2d1",
        "#f0a63b",
        "#17395c",
        "#5dbb8b",
        "#8c7ba8",
        "#c26a3d",
        "#757e89",
        "#b7791f",
    ]
    start = -math.pi / 2
    legend_items: list[tuple[str, str]] = []
    for idx, entry in enumerate(ATTENTION_SCORES):
        score = float(entry["attention_score"])
        end = start + score * math.tau
        color = colors[idx]
        parts.append(f'<path d="{arc_path(cx, cy, radius, start, end)}" fill="{color}" stroke="#ffffff" stroke-width="2.5" />')
        mid = (start + end) / 2
        label_x = cx + math.cos(mid) * (radius * 0.67)
        label_y = cy + math.sin(mid) * (radius * 0.67)
        parts.append(
            f'<text x="{label_x:.2f}" y="{label_y:.2f}" text-anchor="middle" fill="#ffffff" '
            f'font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">{score:.2f}</text>'
        )
        legend_items.append((f'{entry["module"]} ({score:.2f})', color))
        start = end
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="{PANEL}" stroke="{LINE}" stroke-width="2" />')
    parts.append(f'<text x="{cx}" y="{cy - 8}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="700">Attention</text>')
    parts.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="16">Module share</text>')
    parts.append(render_legend(legend_items, 610, 190, 34))
    top_module = max(ATTENTION_SCORES, key=lambda item: item["attention_score"])
    note_lines = wrap_text(
        f'Highest share: {top_module["module"]} at {top_module["attention_score"]:.2f}, reported as the most influential ERP component.',
        54,
    )
    note_y = 565
    for idx, line in enumerate(note_lines):
        parts.append(
            f'<text x="610" y="{note_y + idx * 20}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(line)}</text>'
        )
    return svg_shell(width, height, "".join(parts))


def render_attention_distplot() -> str:
    width, height = 1080, 690
    parts = [svg_header(
        width,
        height,
        "DistPlot: Distribution of Module Attention Scores",
        "Histogram plus kernel-smoothed density using the exact 10 attention values reported in the paper.",
        "Source: Attention score table; no synthetic values added",
    )]
    values = [float(item["attention_score"]) for item in ATTENTION_SCORES]
    chart_x, chart_y = 120, 140
    chart_w, chart_h = 660, 420
    x_min, x_max = 0.03, 0.18
    y_min, y_max = 0.0, 5.0
    parts.append(f'<rect x="{chart_x}" y="{chart_y}" width="{chart_w}" height="{chart_h}" fill="#fffdfa" stroke="{LINE}" rx="18" ry="18" />')
    for grid in range(6):
        y_val = y_min + (y_max - y_min) * grid / 5
        y = lerp(y_val, y_min, y_max, chart_y + chart_h, chart_y)
        parts.append(f'<line x1="{chart_x}" y1="{y:.2f}" x2="{chart_x + chart_w}" y2="{y:.2f}" stroke="#ece4d4" stroke-width="1" />')
        parts.append(f'<text x="{chart_x - 14}" y="{y + 5:.2f}" text-anchor="end" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="13">{y_val:.1f}</text>')
    for grid in range(6):
        x_val = x_min + (x_max - x_min) * grid / 5
        x = lerp(x_val, x_min, x_max, chart_x, chart_x + chart_w)
        parts.append(f'<line x1="{x:.2f}" y1="{chart_y}" x2="{x:.2f}" y2="{chart_y + chart_h}" stroke="#f1ebde" stroke-width="1" />')
        parts.append(f'<text x="{x:.2f}" y="{chart_y + chart_h + 24}" text-anchor="middle" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="13">{x_val:.2f}</text>')

    edges, counts = hist_counts(values, 5)
    for idx, count in enumerate(counts):
        left = lerp(edges[idx], x_min, x_max, chart_x, chart_x + chart_w)
        right = lerp(edges[idx + 1], x_min, x_max, chart_x, chart_x + chart_w)
        bar_y = lerp(count, y_min, y_max, chart_y + chart_h, chart_y)
        parts.append(
            f'<rect x="{left + 6:.2f}" y="{bar_y:.2f}" width="{max(right - left - 12, 10):.2f}" '
            f'height="{chart_y + chart_h - bar_y:.2f}" fill="rgba(23, 57, 92, 0.24)" stroke="{NAVY}" rx="8" ry="8" />'
        )

    sample_x = [x_min + (x_max - x_min) * idx / 140 for idx in range(141)]
    density = gaussian_density(sample_x, values, bandwidth=0.012)
    density_max = max(density) or 1.0
    path_bits = []
    for idx, x_val in enumerate(sample_x):
        x = lerp(x_val, x_min, x_max, chart_x, chart_x + chart_w)
        y = lerp(density[idx] / density_max * 4.4, y_min, y_max, chart_y + chart_h, chart_y)
        command = "M" if idx == 0 else "L"
        path_bits.append(f"{command} {x:.2f} {y:.2f}")
    parts.append(f'<path d="{" ".join(path_bits)}" fill="none" stroke="{AMBER}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />')

    for idx, value in enumerate(values):
        x = lerp(value, x_min, x_max, chart_x, chart_x + chart_w)
        jitter = (idx % 3) * 8
        parts.append(f'<line x1="{x:.2f}" y1="{chart_y + chart_h + 4 + jitter}" x2="{x:.2f}" y2="{chart_y + chart_h + 18 + jitter}" stroke="{TEAL}" stroke-width="2" />')

    parts.append(f'<text x="{chart_x + chart_w / 2}" y="{chart_y + chart_h + 54}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Attention score</text>')
    parts.append(f'<text x="{chart_x - 72}" y="{chart_y + chart_h / 2}" transform="rotate(-90 {chart_x - 72},{chart_y + chart_h / 2})" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Count / scaled density</text>')

    note_lines = wrap_text(
        "The distribution is right-leaning around 0.10 to 0.13, with Module_5 at 0.17 standing out as the clearest high-salience outlier.",
        48,
    )
    base_y = 208
    parts.append(f'<text x="830" y="{base_y - 18}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Interpretation</text>')
    for idx, line in enumerate(note_lines):
        parts.append(f'<text x="830" y="{base_y + idx * 22}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(line)}</text>')
    parts.append(render_legend([("Histogram bins", NAVY), ("Kernel density", AMBER), ("Module rug marks", TEAL)], 830, 360))
    return svg_shell(width, height, "".join(parts))


def render_violin_plot() -> str:
    width, height = 1080, 690
    parts = [svg_header(
        width,
        height,
        "ViolinPlot: Metric Distributions by Model Family",
        "Built from the reported precision, recall, F1-score, and accuracy values for each model family.",
        "Source: Exact published scores; small-sample family distributions are shown transparently",
    )]
    chart_x, chart_y = 130, 150
    chart_w, chart_h = 700, 420
    y_min, y_max = 76.0, 92.0
    parts.append(f'<rect x="{chart_x}" y="{chart_y}" width="{chart_w}" height="{chart_h}" fill="#fffdfa" stroke="{LINE}" rx="18" ry="18" />')
    for grid in range(9):
        y_val = y_min + (y_max - y_min) * grid / 8
        y = lerp(y_val, y_min, y_max, chart_y + chart_h, chart_y)
        parts.append(f'<line x1="{chart_x}" y1="{y:.2f}" x2="{chart_x + chart_w}" y2="{y:.2f}" stroke="#ece4d4" stroke-width="1" />')
        parts.append(f'<text x="{chart_x - 14}" y="{y + 5:.2f}" text-anchor="end" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="13">{y_val:.0f}</text>')
    groups = {
        "Traditional ML": [],
        "Sequence DL": [],
        "Proposed": [],
    }
    for entry in BASELINE_METRICS:
        groups[entry["family"]].extend([
            float(entry["precision"]),
            float(entry["recall"]),
            float(entry["f1_score"]),
            float(entry["accuracy"]),
        ])
    centers = {"Traditional ML": 260, "Sequence DL": 480, "Proposed": 700}
    for label, values in groups.items():
        y_points = [y_min + (y_max - y_min) * idx / 120 for idx in range(121)]
        density = gaussian_density(y_points, values, bandwidth=1.15)
        density_max = max(density) or 1.0
        left_points = []
        right_points = []
        for idx, y_val in enumerate(y_points):
            width_offset = density[idx] / density_max * 56
            y = lerp(y_val, y_min, y_max, chart_y + chart_h, chart_y)
            left_points.append((centers[label] - width_offset, y))
            right_points.append((centers[label] + width_offset, y))
        outline = left_points + list(reversed(right_points))
        path = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in outline) + " Z"
        color = FAMILY_COLORS[label]
        parts.append(f'<path d="{path}" fill="{color}" fill-opacity="0.35" stroke="{color}" stroke-width="2.5" />')
        for idx, value in enumerate(values):
            x = centers[label] + (idx % 4 - 1.5) * 10
            y = lerp(value, y_min, y_max, chart_y + chart_h, chart_y)
            parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="1.5" />')
        parts.append(
            f'<text x="{centers[label]}" y="{chart_y + chart_h + 34}" text-anchor="middle" fill="{INK}" '
            f'font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">{escape(label)}</text>'
        )
    parts.append(f'<text x="{chart_x + chart_w / 2}" y="{chart_y + chart_h + 64}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Model family</text>')
    parts.append(f'<text x="{chart_x - 78}" y="{chart_y + chart_h / 2}" transform="rotate(-90 {chart_x - 78},{chart_y + chart_h / 2})" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Metric score (%)</text>')
    parts.append(render_legend([
        ("Traditional ML baselines", FAMILY_COLORS["Traditional ML"]),
        ("Sequence DL baseline (GRU)", FAMILY_COLORS["Sequence DL"]),
        ("Proposed BiLSTM-Attention", FAMILY_COLORS["Proposed"]),
    ], 860, 220, 36))
    note_lines = wrap_text(
        "The proposed family is narrowly concentrated near 90%, while the traditional baselines occupy a lower and wider score band.",
        44,
    )
    for idx, line in enumerate(note_lines):
        parts.append(f'<text x="860" y="{390 + idx * 22}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(line)}</text>')
    return svg_shell(width, height, "".join(parts))


def render_pairplot() -> str:
    width, height = 1180, 1180
    metrics = [
        ("precision", "Precision"),
        ("recall", "Recall"),
        ("f1_score", "F1-score"),
        ("accuracy", "Accuracy"),
    ]
    cell = 220
    gap = 26
    start_x = 170
    start_y = 150
    header = svg_header(
        width,
        height,
        "PairPlot: Relationships Among Reported Performance Metrics",
        "Scatter matrix for the exact model-level scores reported in the paper.",
        "Source: Baseline comparison table; each point is a published model result",
    )
    parts = [header]
    bounds = {}
    for key, _label in metrics:
        values = [float(item[key]) for item in BASELINE_METRICS]
        bounds[key] = (min(values) - 1.0, max(values) + 1.0)

    for row, (y_key, y_label) in enumerate(metrics):
        for col, (x_key, x_label) in enumerate(metrics):
            x0 = start_x + col * (cell + gap)
            y0 = start_y + row * (cell + gap)
            parts.append(f'<rect x="{x0}" y="{y0}" width="{cell}" height="{cell}" fill="#fffdfa" stroke="{LINE}" rx="16" ry="16" />')
            if row == 0:
                parts.append(f'<text x="{x0 + cell / 2}" y="{y0 - 16}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15" font-weight="700">{x_label}</text>')
            if col == 0:
                parts.append(f'<text x="{x0 - 18}" y="{y0 + cell / 2}" text-anchor="end" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15" font-weight="700">{y_label}</text>')

            if x_key == y_key:
                values = [float(item[x_key]) for item in BASELINE_METRICS]
                edges, counts = hist_counts(values, 4)
                count_max = max(counts) or 1
                for idx, count in enumerate(counts):
                    left = lerp(edges[idx], bounds[x_key][0], bounds[x_key][1], x0 + 18, x0 + cell - 18)
                    right = lerp(edges[idx + 1], bounds[x_key][0], bounds[x_key][1], x0 + 18, x0 + cell - 18)
                    bar_y = y0 + cell - 22 - (count / count_max) * (cell - 58)
                    parts.append(
                        f'<rect x="{left + 4:.2f}" y="{bar_y:.2f}" width="{max(right - left - 8, 10):.2f}" '
                        f'height="{y0 + cell - 22 - bar_y:.2f}" fill="{NAVY}" fill-opacity="0.22" stroke="{NAVY}" rx="6" ry="6" />'
                    )
            else:
                x_min, x_max = bounds[x_key]
                y_min, y_max = bounds[y_key]
                for entry in BASELINE_METRICS:
                    x = lerp(float(entry[x_key]), x_min, x_max, x0 + 24, x0 + cell - 24)
                    y = lerp(float(entry[y_key]), y_min, y_max, y0 + cell - 24, y0 + 24)
                    label = entry["model"]
                    color = MODEL_COLORS["BiLSTM-Attention" if label == "BiLSTM-Attention" else label]
                    radius = 8 if label == "BiLSTM-Attention" else 6
                    parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}" fill-opacity="0.9" stroke="#ffffff" stroke-width="1.5" />')
    legend = render_legend(
        [(item["model"], MODEL_COLORS["BiLSTM-Attention" if item["model"] == "BiLSTM-Attention" else item["model"]]) for item in BASELINE_METRICS],
        860,
        190,
        34,
    )
    parts.append(legend)
    note_lines = wrap_text(
        "The proposed model consistently occupies the top-right region of the scatter cells, reflecting across-the-board gains instead of a single-metric tradeoff.",
        38,
    )
    for idx, line in enumerate(note_lines):
        parts.append(f'<text x="860" y="{390 + idx * 22}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(line)}</text>')
    return svg_shell(width, height, "".join(parts))


def render_jointplot() -> str:
    width, height = 1080, 760
    parts = [svg_header(
        width,
        height,
        "JointPlot: Precision vs Recall Across Reported Models",
        "Main scatter with marginal histograms for the exact precision and recall scores.",
        "Source: Baseline comparison table",
    )]
    main_x, main_y = 170, 210
    main_w, main_h = 560, 360
    top_h = 110
    right_w = 110
    x_min, x_max = 79.0, 91.0
    y_min, y_max = 76.0, 92.0
    parts.append(f'<rect x="{main_x}" y="{main_y}" width="{main_w}" height="{main_h}" fill="#fffdfa" stroke="{LINE}" rx="18" ry="18" />')
    parts.append(f'<rect x="{main_x}" y="{main_y - top_h - 16}" width="{main_w}" height="{top_h}" fill="#fffdfa" stroke="{LINE}" rx="16" ry="16" />')
    parts.append(f'<rect x="{main_x + main_w + 16}" y="{main_y}" width="{right_w}" height="{main_h}" fill="#fffdfa" stroke="{LINE}" rx="16" ry="16" />')

    for grid in range(5):
        x_val = x_min + (x_max - x_min) * grid / 4
        x = lerp(x_val, x_min, x_max, main_x, main_x + main_w)
        parts.append(f'<line x1="{x:.2f}" y1="{main_y}" x2="{x:.2f}" y2="{main_y + main_h}" stroke="#ece4d4" stroke-width="1" />')
        parts.append(f'<text x="{x:.2f}" y="{main_y + main_h + 24}" text-anchor="middle" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="13">{x_val:.1f}</text>')
    for grid in range(5):
        y_val = y_min + (y_max - y_min) * grid / 4
        y = lerp(y_val, y_min, y_max, main_y + main_h, main_y)
        parts.append(f'<line x1="{main_x}" y1="{y:.2f}" x2="{main_x + main_w}" y2="{y:.2f}" stroke="#ece4d4" stroke-width="1" />')
        parts.append(f'<text x="{main_x - 14}" y="{y + 5:.2f}" text-anchor="end" fill="{MUTED}" font-family="Arial, Helvetica, sans-serif" font-size="13">{y_val:.1f}</text>')

    precision_values = [float(item["precision"]) for item in BASELINE_METRICS]
    recall_values = [float(item["recall"]) for item in BASELINE_METRICS]
    edges_x, counts_x = hist_counts(precision_values, 4)
    edges_y, counts_y = hist_counts(recall_values, 4)
    max_x_count = max(counts_x) or 1
    max_y_count = max(counts_y) or 1

    for idx, count in enumerate(counts_x):
        left = lerp(edges_x[idx], x_min, x_max, main_x + 10, main_x + main_w - 10)
        right = lerp(edges_x[idx + 1], x_min, x_max, main_x + 10, main_x + main_w - 10)
        bar_h = (count / max_x_count) * (top_h - 24)
        parts.append(
            f'<rect x="{left + 4:.2f}" y="{main_y - 18 - bar_h:.2f}" width="{max(right - left - 8, 10):.2f}" height="{bar_h:.2f}" '
            f'fill="{TEAL}" fill-opacity="0.28" stroke="{TEAL}" rx="6" ry="6" />'
        )
    for idx, count in enumerate(counts_y):
        low = lerp(edges_y[idx], y_min, y_max, main_y + main_h - 10, main_y + 10)
        high = lerp(edges_y[idx + 1], y_min, y_max, main_y + main_h - 10, main_y + 10)
        bar_w = (count / max_y_count) * (right_w - 28)
        parts.append(
            f'<rect x="{main_x + main_w + 20:.2f}" y="{high + 4:.2f}" width="{bar_w:.2f}" height="{max(low - high - 8, 10):.2f}" '
            f'fill="{AMBER}" fill-opacity="0.26" stroke="{AMBER}" rx="6" ry="6" />'
        )

    for entry in BASELINE_METRICS:
        x = lerp(float(entry["precision"]), x_min, x_max, main_x + 24, main_x + main_w - 24)
        y = lerp(float(entry["recall"]), y_min, y_max, main_y + main_h - 24, main_y + 24)
        label = entry["model"]
        color = MODEL_COLORS["BiLSTM-Attention" if label == "BiLSTM-Attention" else label]
        radius = 9 if label == "BiLSTM-Attention" else 7
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}" stroke="#ffffff" stroke-width="2" />')
        parts.append(f'<text x="{x + 12:.2f}" y="{y - 10:.2f}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="12">{escape(label)}</text>')

    parts.append(f'<text x="{main_x + main_w / 2}" y="{main_y + main_h + 56}" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Precision (%)</text>')
    parts.append(f'<text x="{main_x - 78}" y="{main_y + main_h / 2}" transform="rotate(-90 {main_x - 78},{main_y + main_h / 2})" text-anchor="middle" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Recall (%)</text>')
    parts.append(render_legend([
        ("Precision histogram", TEAL),
        ("Recall histogram", AMBER),
        ("Model scatter points", NAVY),
    ], 820, 236))
    note_lines = wrap_text(
        "The joint distribution trends upward, and the BiLSTM-Attention point anchors the best combined precision and recall region.",
        42,
    )
    for idx, line in enumerate(note_lines):
        parts.append(f'<text x="820" y="{392 + idx * 22}" fill="{INK}" font-family="Arial, Helvetica, sans-serif" font-size="15">{escape(line)}</text>')
    return svg_shell(width, height, "".join(parts))


def generate_svg_assets() -> None:
    write_text(DOCS_IMAGE_DIR / "performance-heatmap.svg", render_heatmap())
    write_text(DOCS_IMAGE_DIR / "attention-pie.svg", render_attention_pie())
    write_text(DOCS_IMAGE_DIR / "attention-distplot.svg", render_attention_distplot())
    write_text(DOCS_IMAGE_DIR / "model-family-violin.svg", render_violin_plot())
    write_text(DOCS_IMAGE_DIR / "metrics-pairplot.svg", render_pairplot())
    write_text(DOCS_IMAGE_DIR / "precision-recall-jointplot.svg", render_jointplot())


def main() -> None:
    ensure_dirs()
    generate_baseline_metrics_csv()
    generate_attention_csv()
    generate_training_curve_csv()
    generate_hyperparameters_csv()
    generate_json_exports()
    archive_paper_assets()
    stage_docs_assets()
    generate_svg_assets()


if __name__ == "__main__":
    main()
