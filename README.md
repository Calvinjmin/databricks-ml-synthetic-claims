# Databricks ML Onboarding: Claims Fraud Detection

End-to-end ML workflow for detecting fraudulent insurance claims using Databricks, MLflow, and Unity Catalog.

## Quick Start

**Databricks (Recommended)**:
1. Import notebooks from `src/` to your workspace
2. Update `CATALOG_NAME` in each notebook
3. Run in order: 01 → 02 → 03

**Local Development**:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
databricks configure  # Set up Unity Catalog access
```

## Notebooks

1. **01_synthetic_data_generation.ipynb** - Generate 10k synthetic claims → `{CATALOG}.claims_data.raw_claims`
2. **02_feature_engineering.ipynb** - Create 30+ features → `{CATALOG}.claims_data.claims_features`
3. **03_model_training_mlflow.ipynb** - Train 3 models (LogReg, RF, GB), register best to Unity Catalog

## Requirements

- Python 3.11+
- Databricks workspace with Unity Catalog
- Dependencies in [requirements.txt](requirements.txt)
