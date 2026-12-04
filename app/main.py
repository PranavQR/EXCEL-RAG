
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request

from app.schemas import ChatRequest

from excel_testing.rag_engine import (
    generate_answer,
    get_embedding_model,
    get_groq_client,
    get_qdrant_client,
    retrieve_products,
)


# Initialize resources when FastAPI starts
@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Loading RAG resources...")

    try:
        app.state.embed_model = get_embedding_model()
        app.state.qdrant_client = get_qdrant_client()
        app.state.groq_client = get_groq_client()

        print("All RAG resources loaded successfully!")

        yield

    finally:
        print("Shutting down RAG resources...")

        if hasattr(app.state, "qdrant_client"):
            app.state.qdrant_client.close()


# Create FastAPI application
app = FastAPI(
    title="EXCEL-RAG API",
    description="Amazon Product RAG Assistant API",
    version="2.0.0",
    lifespan=lifespan,
)


# Welcome endpoint
# @app.get("/")
# def home():
#     return {
#         "message": "Welcome to EXCEL-RAG API!",
#         "status": "running",
#     }


# # Health endpoint
# @app.get("/health")
# def health_check():
#     return {
#         "status": "healthy",
#         "application": "EXCEL-RAG",
#     }


# RAG chat endpoint
@app.post("/chat")
def chat(request: ChatRequest, http_request: Request):

    try:

        # Access initialized resources
        embed_model = http_request.app.state.embed_model
        qdrant_client = http_request.app.state.qdrant_client
        groq_client = http_request.app.state.groq_client

        # Retrieve relevant products from Qdrant
        retrieved_products = retrieve_products(
            question=request.question,
            model=embed_model,
            qdrant=qdrant_client,
            top_k=10,
        )

        # Generate answer using Groq
        answer = generate_answer(
            question=request.question,
            products=retrieved_products,
            groq_client=groq_client,
            # chat_history=request.chat_history,
        )

        return {
            "question": request.question,
            "answer": answer,
            # "retrieved_products": retrieved_products,
            # "total_products_retrieved": len(retrieved_products),
        } 

    except Exception as e:

        print(f"Chat endpoint error: {e}")

        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your RAG request.",
        )
