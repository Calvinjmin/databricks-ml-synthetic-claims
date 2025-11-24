"""
Configuration file for catalog, schema, and table names.

Update these values to match your Databricks environment.
"""

# Unity Catalog Configuration
CATALOG_NAME = "INSERT_CATALOG_NAME"  # Replace with your catalog name
SCHEMA_NAME = "claims_data"     # Schema/database name

# Table Names
RAW_CLAIMS_TABLE = "raw_claims"           # Raw claims data
CLAIMS_FEATURES_TABLE = "claims_features" # Engineered features
CLAIMS_FRAUD_MODEL = "claims_fraud_model" # MLflow model name

# Data Generation Configuration
NUM_RECORDS = 10000  # Number of synthetic records to generate

# Model Training Configuration
TEST_SIZE = 0.2      # Test split ratio
RANDOM_STATE = 42    # Random seed for reproducibility

# Helper Functions
def get_full_table_name(table_name: str) -> str:
    """Get fully qualified table name in format: catalog.schema.table"""
    return f"{CATALOG_NAME}.{SCHEMA_NAME}.{table_name}"

def get_model_name() -> str:
    """Get fully qualified model name for Unity Catalog"""
    return f"{CATALOG_NAME}.{SCHEMA_NAME}.{CLAIMS_FRAUD_MODEL}"

# Pre-computed full table paths for convenience
RAW_CLAIMS_PATH = get_full_table_name(RAW_CLAIMS_TABLE)
CLAIMS_FEATURES_PATH = get_full_table_name(CLAIMS_FEATURES_TABLE)
MODEL_NAME = get_model_name()
