#qdrant_collection.py
from qdrant_client.models import VectorParams, Distance

from excel_testing.qdrant_connection import connect_qdrant


# Collection configuration
COLLECTION_NAME = "amazon_products"

VECTOR_SIZE = 384


def create_collection():

    # Connect to Qdrant Cloud
    client = connect_qdrant()

    try:
        # Check whether collection already exists
        if client.collection_exists(COLLECTION_NAME):

            print(f"\nCollection '{COLLECTION_NAME}' already exists.")

        else:

            # Create a new collection
            client.create_collection(
                collection_name=COLLECTION_NAME,

                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

            print(f"\nCollection '{COLLECTION_NAME}' created successfully!")

        # Display collection information
        info = client.get_collection(COLLECTION_NAME)

        print("\n========== COLLECTION DETAILS ==========")
        print("Collection name:", COLLECTION_NAME)
        print("Vector size:", info.config.params.vectors.size)
        print("Distance metric:", info.config.params.vectors.distance)
        print("Stored points:", info.points_count)

    finally:
        client.close()


if __name__ == "__main__":
    create_collection()
