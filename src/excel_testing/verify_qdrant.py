#verify_qdrant.py
from excel_testing.qdrant_connection import connect_qdrant

COLLECTION_NAME = "amazon_products"


def verify_data():

    print("\nConnecting to Qdrant Cloud...")

    client = connect_qdrant()

    try:

        # Retrieve 3 records from Qdrant
        records, next_page = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=3,
            with_payload=True,
            with_vectors=False
        )

        print("\n========== QDRANT DATA VERIFICATION ==========")

        print("Records retrieved:", len(records))

        for index, point in enumerate(records, start=1):

            print(f"\n========== RECORD {index} ==========")

            payload = point.payload

            print("Qdrant Point ID:", point.id)

            print("Product ID:", payload.get("product_id"))
            print("Product Name:", payload.get("product_name"))
            print("Discounted Price:", payload.get("discounted_price"))
            print("Actual Price:", payload.get("actual_price"))
            print("Rating:", payload.get("rating"))
            print("Category:", payload.get("category"))

            print("Number of original fields:", len(payload))

            print("Description:", str(
                payload.get("about_product", "")
            )[:200])

            print("Review:", str(
                payload.get("review_content", "")
            )[:200])

        print("\n========== VERIFICATION SUMMARY ==========")

        print("Collection:", COLLECTION_NAME)

        info = client.get_collection(COLLECTION_NAME)

        print("Total stored points:", info.points_count)

        if records:
            print(
                "Payload fields in first record:",
                len(records[0].payload)
            )

            print("Payload verification: SUCCESS")

        else:
            print("No records found!")

    finally:
        client.close()


if __name__ == "__main__":
    verify_data()
