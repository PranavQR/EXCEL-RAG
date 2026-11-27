#qdrant_connection.py
import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient

# Load credentials from .env
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")


def connect_qdrant():

    # Check whether credentials exist
    if not QDRANT_URL or not QDRANT_API_KEY:
        raise ValueError(
            "QDRANT_URL or QDRANT_API_KEY is missing from .env"
        )

    print("Connecting to Qdrant Cloud...")

    # Create Qdrant client
    client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        timeout=30
    )

    # Verify connection by requesting collection information
    collections = client.get_collections()

    print("\nConnection successful!")
    print("Qdrant Cloud is responding.")

    print("\nExisting collections:")

    if collections.collections:
        for collection in collections.collections:
            print("-", collection.name)
    else:
        print("No collections found yet.")

    return client


if __name__ == "__main__":
    client = connect_qdrant()
    client.close()
