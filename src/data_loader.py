import pandas as pd
from pathlib import Path

def load_dataset():
    project_folder = Path(__file__).resolve().parent.parent
    csv_path = project_folder / "data" / "institution_courses.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset file not found at {csv_path}")

    df = pd.read_csv(csv_path)

    if df.empty:
        raise ValueError("The dataset is empty. Please check the CSV file.")

    return df 
