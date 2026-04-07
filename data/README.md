# Data Provenance

This repository does not include the original ERP dataset or raw training logs.
The data files in this folder are therefore split into two categories:

- Exact exports from the paper:
  - `baseline_metrics.csv`
  - `attention_scores.csv`
  - `hyperparameters.csv`
- Carefully reconstructed support data:
  - `reconstructed_training_curves.csv`

The reconstructed training curves were digitized manually from the published
accuracy and loss figures because the repository bundle does not include epoch
logs. The reconstruction is used for web storytelling and should not be treated
as the original experiment trace.

`research_data.json` combines publication metadata, exact table values, and the
reconstructed training series into a single machine-readable file for the docs
site and downstream reuse.
