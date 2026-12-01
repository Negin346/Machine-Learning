from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

#Define data directories
DATA_DIR = PROJECT_ROOT /"data"
RAW_DATA_DIR = DATA_DIR /"raw"
PROCESSED_DATA_DIR = DATA_DIR /"processed"

# Define project output directories
MODEL_DIR = PROJECT_ROOT /"models"
REPORTS_DIR = PROJECT_ROOT /"reports"

# Define the path to the raw Heart Disease dataset
BREAST_DATASET = RAW_DATA_DIR /"Breast Cancer Wisconsin (Diagnostic) Data Set.csv"

