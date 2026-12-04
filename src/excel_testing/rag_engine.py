import os
from dotenv import load_dotenv
from groq import Groq
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

load_dotenv()

COLLECTION_NAME = "amazon_products"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-120b"  # Fast, reliable Groq production model


def get_embedding_model() -> SentenceTransformer:
    return SentenceTransformer(EMBEDDING_MODEL)


def get_qdrant_client() -> QdrantClient:
    url = os.getenv("QDRANT_URL")
    api_key = os.getenv("QDRANT_API_KEY")
    if not url or not api_key:
        raise ValueError("QDRANT_URL or QDRANT_API_KEY is missing from .env")
    return QdrantClient(url=url, api_key=api_key, timeout=30)


def get_groq_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")
    return Groq(api_key=api_key)


def retrieve_products(
    question: str,
    model: SentenceTransformer,
    qdrant: QdrantClient,
    top_k: int = 10,
) -> list[dict]:
    query_vector = model.encode(
        question,
        convert_to_numpy=True,
        normalize_embeddings=True,
    ).tolist()

    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True,
        with_vectors=False,
    )

    retrieved = []
    for point in results.points:
        payload = point.payload or {}
        retrieved.append({
            "score": round(point.score, 4),
            "product_id": payload.get("product_id"),
            "product_name": payload.get("product_name"),
            "category": payload.get("category"),
            "discounted_price": payload.get("discounted_price"),
            "actual_price": payload.get("actual_price"),
            "rating": payload.get("rating"),
            "rating_count": payload.get("rating_count"),
            "about_product": payload.get("about_product", ""),
            "review_title": payload.get("review_title", ""),
            "review_content": payload.get("review_content", ""),
        })
    return retrieved


def format_context(products: list[dict]) -> str:
    if not products:
        return "No matching products found in the database."

    blocks = []
    for idx, p in enumerate(products, start=1):
        blocks.append(
            f"--- Product {idx} (Relevance: {p['score']}) ---\n"
            f"Name: {p['product_name']}\n"
            f"Category: {p['category']}\n"
            f"Discounted Price: {p['discounted_price']} | Actual Price: {p['actual_price']}\n"
            f"Rating: {p['rating']} ({p['rating_count']} ratings)\n"
            f"Description: {str(p['about_product'])[:600]}\n"
            f"Review Highlights: {str(p['review_title'])[:300]}\n"
            f"Customer Reviews: {str(p['review_content'])[:800]}"
        )
    return "\n\n".join(blocks)


def generate_answer(
    question: str,
    products: list[dict],
    groq_client: Groq,
    chat_history: list[dict] | None = None,
) -> str:
    context = format_context(products)

    system_prompt = (
        "You are a helpful product assistant for an Amazon product catalog. "
        "Answer the user's question strictly using the retrieved product data provided below. "
        "Include specific product names, prices, ratings, and customer feedback where relevant. "
        "If the provided products do not contain enough information to answer the question, "
        "clearly state what is missing instead of guessing."
    )

    messages = [{"role": "system", "content": system_prompt}]

    # Include last 4 turns of conversation for follow-up context
    if chat_history:
        for msg in chat_history[-4:]:
            messages.append({"role": msg["role"], "content": msg["content"]})

    user_prompt = (
        f"Retrieved Product Context:\n{context}\n\n"
        f"User Question: {question}"
    )
    messages.append({"role": "user", "content": user_prompt})

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.2,
        max_tokens=1024,
    )

    return response.choices[0].message.content