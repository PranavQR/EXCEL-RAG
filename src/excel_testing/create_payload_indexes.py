from qdrant_client.models import PayloadSchemaType

from excel_testing.qdrant_connection import connect_qdrant

COLLECTION_NAME = "amazon_products"


def create_payload_indexes():
    print("\nConnecting to Qdrant Cloud...")
    client = connect_qdrant()

    indexes = [
        ("product_name", PayloadSchemaType.KEYWORD),
        ("product_id", PayloadSchemaType.KEYWORD),
        ("category", PayloadSchemaType.KEYWORD),
        ("discounted_price", PayloadSchemaType.FLOAT),
        ("rating", PayloadSchemaType.FLOAT),
    ]

    try:
        for field_name, schema_type in indexes:
            print(f"Creating payload index for '{field_name}' ({schema_type})...")
            client.create_payload_index(
                collection_name=COLLECTION_NAME,
                field_name=field_name,
                field_schema=schema_type,
                wait=True,
            )
        print("\nAll payload indexes created successfully!")
    finally:
        client.close()


if __name__ == "__main__":
    create_payload_indexes()


















# #create_payload_indexes.py
# from qdrant_client.models import PayloadSchemaType

# from excel_testing.qdrant_connection import connect_qdrant


# COLLECTION_NAME = "amazon_products"


# def create_payload_indexes():

#     print("\nConnecting to Qdrant Cloud...")

#     client = connect_qdrant()

#     try:
#         print("\nCreating payload index...")

#         client.create_payload_index(
#             collection_name=COLLECTION_NAME,
#             field_name="product_id",
#             field_schema=PayloadSchemaType.KEYWORD,
#             wait=True
#         )

#         print("\nPayload index created successfully!")

#         print("Field: product_id")
#         print("Type: KEYWORD")

#     finally:
#         client.close()


# if __name__ == "__main__":
#     create_payload_indexes()
