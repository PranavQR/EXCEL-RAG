#sematic_search.py
from sentence_transformers import SentenceTransformer

from excel_testing.qdrant_connection import connect_qdrant


COLLECTION_NAME = "amazon_products"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K = 10


def semantic_search():

    # Step 1: Get the user's question
    question = input("\nAsk a question about your products: ")

    if not question.strip():
        print("Please enter a question.")
        return

    # Step 2: Load the same embedding model
    print("\nLoading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    # Step 3: Convert question into an embedding
    print("Converting question into embedding...")

    query_vector = model.encode(
        question,
        convert_to_numpy=True,
        normalize_embeddings=True
    ).tolist()

    print("Question embedding dimensions:", len(query_vector))

    # Step 4: Connect to Qdrant Cloud
    client = connect_qdrant()

    try:

        # Step 5: Search for similar vectors
        print("\nSearching Qdrant Cloud...")

        results = client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=TOP_K,
            with_payload=True,
            with_vectors=False
        )

        # Step 6: Display retrieved products
        print("\n========== SEARCH RESULTS ==========")

        if not results.points:
            print("No matching products found.")
            return

        for index, point in enumerate(results.points, start=1):

            payload = point.payload

            print(f"\n========== RESULT {index} ==========")

            print("Similarity score:", round(point.score, 4))

            print("Product ID:", payload.get("product_id"))

            print("Product Name:", payload.get("product_name"))

            print("Category:", payload.get("category"))

            print("Discounted Price:", payload.get("discounted_price"))

            print("Actual Price:", payload.get("actual_price"))

            print("Rating:", payload.get("rating"))

            print(
                "Product Description:",
                str(payload.get("about_product", ""))[:300]
            )

            print(
                "Customer Reviews:",
                str(payload.get("review_content", ""))[:500]
            )

        print("\n========== SEARCH COMPLETE ==========")

    finally:
        client.close()


if __name__ == "__main__":
    semantic_search()
