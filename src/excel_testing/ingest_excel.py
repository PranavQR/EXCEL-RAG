#ingest_excel.py
import pandas as pd
from sentence_transformers import SentenceTransformer
from qdrant_client.models import PointStruct
from uuid import uuid5, NAMESPACE_URL

from excel_testing.qdrant_connection import connect_qdrant


# Configuration
EXCEL_FILE = "data/sales.xlsx"
COLLECTION_NAME = "amazon_products"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

BATCH_SIZE = 64


def load_excel():

    print("\nReading Excel file...")

    df = pd.read_excel(EXCEL_FILE)

    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))

    return df


def create_search_text(row):

    # Create meaningful text for semantic search
    text = f"""
    Product Name: {row['product_name']}

    Category: {row['category']}

    Product Description: {row['about_product']}

    Customer Review Titles: {row['review_title']}

    Customer Reviews: {row['review_content']}
    """

    return text


def create_payload(row):

    # Preserve every original Excel column
    payload = {}

    for column, value in row.items():

        if pd.isna(value):
            payload[column] = None

        elif hasattr(value, "item"):
            payload[column] = value.item()

        else:
            payload[column] = value

    return payload


def ingest_data():

    # Step 1: Read Excel
    df = load_excel()

    # Step 2: Create searchable text
    print("\nPreparing searchable text...")

    texts = [
        create_search_text(row)
        for _, row in df.iterrows()
    ]

    # Step 3: Load embedding model
    print("\nLoading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    # Allow a longer input than the default
    model.max_seq_length = 512

    print("Embedding model loaded.")

    # Step 4: Generate embeddings
    print("\nGenerating embeddings...")

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    print("Embeddings generated:", embeddings.shape)

    # Step 5: Prepare Qdrant points
    print("\nPreparing Qdrant points...")

    points = []

    for index, (_, row) in enumerate(df.iterrows()):

        # Stable unique ID for each Excel row
        point_id = str(
            uuid5(
                NAMESPACE_URL,
                f"sales.xlsx:row:{index}"
            )
        )

        point = PointStruct(
            id=point_id,

            vector=embeddings[index].tolist(),

            payload=create_payload(row)
        )

        points.append(point)

    print("Total points prepared:", len(points))

    # Step 6: Connect to Qdrant Cloud
    print("\nConnecting to Qdrant Cloud...")

    client = connect_qdrant()

    try:

        # Step 7: Upload points in batches
        print("\nUploading data to Qdrant Cloud...")

        client.upload_points(
            collection_name=COLLECTION_NAME,
            points=points,
            batch_size=BATCH_SIZE,
            parallel=1,
            wait=True
        )

        print("\nUpload completed successfully!")

        # Step 8: Verify stored data
        info = client.get_collection(COLLECTION_NAME)

        print("\n========== INGESTION SUMMARY ==========")

        print("Collection:", COLLECTION_NAME)
        print("Excel rows:", len(df))
        print("Points uploaded:", len(points))
        print("Points in Qdrant:", info.points_count)

        print("\n========== INGESTION COMPLETE ==========")

    finally:
        client.close()


if __name__ == "__main__":
    ingest_data()
