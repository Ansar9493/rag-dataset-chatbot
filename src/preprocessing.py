
import pandas as pd


def preprocess_dataset(df):
    # Make a copy so the original data is not changed
    df = df.copy()

    # Remove rows that contain no useful information
    df = df.dropna(how="all")

    # Remove extra spaces from text columns
    text_columns = [
        "state",
        "region",
        "institution_name",
        "address",
        "approved_course",
        "stage"
    ]

    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    # Convert numeric columns into numbers
    numeric_columns = [
        "institution_id",
        "approved_units",
        "approved_seats",
        "source_page"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove rows missing essential information
    df = df.dropna(
        subset=[
            "institution_name",
            "approved_course",
            "approved_seats"
        ]
    )

    return df


def create_documents(df):
    documents = []

    for _, row in df.iterrows():
        document = (
            f"Institution: {row['institution_name']}. "
            f"State: {row['state']}. "
            f"Region: {row['region']}. "
            f"Address: {row['address']}. "
            f"Approved Course: {row['approved_course']}. "
            f"Stage: {row['stage']}. "
            f"Approved Units: {row['approved_units']}. "
            f"Approved Seats: {row['approved_seats']}. "
            f"Source Page: {row['source_page']}."
        )

        documents.append(document)

    return documents
