import streamlit as st
from excel_testing.rag_engine import (
    generate_answer,
    get_embedding_model,
    get_groq_client,
    get_qdrant_client,
    retrieve_products,
)

st.set_page_config(page_title="Amazon Product RAG Assistant", page_icon="🛍️", layout="wide")


# Cache heavy resources so they load only once
@st.cache_resource
def load_resources():
    embed_model = get_embedding_model()
    qdrant = get_qdrant_client()
    groq = get_groq_client()
    return embed_model, qdrant, groq


embed_model, qdrant_client, groq_client = load_resources()

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    top_k = st.slider("Products to retrieve (Top-K)", min_value=1, max_value=10, value=5)
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

st.title("🛍️ Amazon Product Q&A Assistant")
st.caption("Ask questions about products, prices, ratings, or customer reviews from your Excel dataset.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message and message["sources"]:
            with st.expander("View Retrieved Products"):
                for idx, prod in enumerate(message["sources"], start=1):
                    st.markdown(
                        f"**{idx}. {prod['product_name']}** *(Score: {prod['score']})*  \n"
                        f"Price: **{prod['discounted_price']}** (MRP: {prod['actual_price']}) | "
                        f"Rating: ⭐ **{prod['rating']}** ({prod['rating_count']})"
                    )

# Chat input
if question := st.chat_input("e.g., Suggest a fast charging USB-C cable under ₹300 with good reviews"):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    # Retrieve & Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching catalog and generating answer..."):
            retrieved_products = retrieve_products(
                question=question,
                model=embed_model,
                qdrant=qdrant_client,
                top_k=top_k,
            )

            answer = generate_answer(
                question=question,
                products=retrieved_products,
                groq_client=groq_client,
                chat_history=st.session_state.messages[:-1],
            )

        st.markdown(answer)

        if retrieved_products:
            with st.expander("View Retrieved Products"):
                for idx, prod in enumerate(retrieved_products, start=1):
                    st.markdown(
                        f"**{idx}. {prod['product_name']}** *(Score: {prod['score']})*  \n"
                        f"Price: **{prod['discounted_price']}** (MRP: {prod['actual_price']}) | "
                        f"Rating: ⭐ **{prod['rating']}** ({prod['rating_count']})"
                    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": retrieved_products,
    })