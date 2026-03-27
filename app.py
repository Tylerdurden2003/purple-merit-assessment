# app.py
# Streamlit UI for ShopMart Support Resolution Agent
# Wraps the 4-agent CrewAI system in a clean interface
# Shows agent reasoning, citations, and compliance status

import streamlit as st
import json
import time
from agents import run_support_resolution

st.set_page_config(
    page_title="ShopMart Support Agent",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ ShopMart AI Support Resolution Agent")
st.caption(
    "Multi-agent RAG system — Triage → Policy Retrieval → "
    "Resolution → Compliance Audit"
)

# ── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Agent Pipeline")
    st.markdown("**1. 🔍 Triage Agent**")
    st.caption("Classifies issue, identifies missing info")
    st.markdown("**2. 📋 Policy Retriever Agent**")
    st.caption("Queries ChromaDB, returns citations")
    st.markdown("**3. ✍️ Resolution Writer Agent**")
    st.caption("Drafts grounded customer response")
    st.markdown("**4. ✅ Compliance Agent**")
    st.caption("Blocks unsupported claims, approves final response")
    st.divider()
    st.markdown("**Policy Knowledge Base**")
    st.caption("12 documents | 96 chunks | all-MiniLM-L6-v2 embeddings")
    st.caption("Vector store: ChromaDB | Similarity: cosine")
    st.divider()
    st.markdown("**LLM**")
    st.caption("groq/llama-3.1-8b-instant | temperature=0")

# ── MAIN FORM ─────────────────────────────────────────────────────────────────
st.subheader("Submit Support Ticket")

col1, col2 = st.columns([3, 2])

with col1:
    ticket_text = st.text_area(
        "Customer Ticket",
        placeholder="e.g. My order arrived late and the cookies are melted. I want a full refund.",
        height=120
    )

with col2:
    st.markdown("**Order Context**")
    order_date = st.date_input("Order Date")
    item_category = st.selectbox(
        "Item Category",
        ["apparel", "electronics", "perishable", "hygiene",
         "digital", "custom", "home_goods", "temperature_sensitive", "other"]
    )
    fulfillment_type = st.selectbox(
        "Fulfillment Type",
        ["first-party", "marketplace"]
    )
    shipping_region = st.selectbox(
        "Shipping Region",
        ["India", "European Union", "United States", "Other"]
    )
    order_status = st.selectbox(
        "Order Status",
        ["placed", "processing", "shipped", "delivered", "returned"]
    )
    order_value = st.number_input(
        "Order Value (USD)", min_value=0.0, value=50.0)
    delivery_date = st.date_input("Delivery Date (if delivered)", value=None)

analyze_btn = st.button(
    "🚀 Run Agent Pipeline",
    type="primary",
    use_container_width=True
)

# ── EXAMPLE TICKETS ───────────────────────────────────────────────────────────
st.divider()
st.subheader("Quick Test Examples")

examples = {
    "🍪 Melted Cookies (Perishable)": {
        "ticket": "My order arrived late and the cookies are melted. I want a full refund and to keep the item.",
        "category": "perishable", "status": "delivered", "region": "India",
        "value": 45.0, "fulfillment": "first-party"
    },
    "💄 Opened Lipstick (Hygiene)": {
        "ticket": "I want to return this lipstick. I opened it to check the color but didn't use it.",
        "category": "hygiene", "status": "delivered", "region": "India",
        "value": 35.0, "fulfillment": "first-party"
    },
    "📱 Wrong Item Delivered": {
        "ticket": "I received the wrong item. I ordered a blue shirt but got a red one.",
        "category": "apparel", "status": "delivered", "region": "India",
        "value": 45.0, "fulfillment": "first-party"
    },
    "🔒 Account Hacked": {
        "ticket": "I think someone hacked my account and placed orders without my permission.",
        "category": "electronics", "status": "placed", "region": "India",
        "value": 450.0, "fulfillment": "first-party"
    }
}

example_cols = st.columns(4)
for i, (label, data) in enumerate(examples.items()):
    with example_cols[i]:
        if st.button(label, use_container_width=True):
            st.session_state["example_ticket"] = data["ticket"]
            st.session_state["example_category"] = data["category"]

# ── RUN ANALYSIS ──────────────────────────────────────────────────────────────
if analyze_btn:
    if not ticket_text:
        st.error("Please enter a support ticket")
    else:
        order_context = {
            "order_date": str(order_date),
            "delivery_date": str(delivery_date) if delivery_date else None,
            "item_category": item_category,
            "fulfillment_type": fulfillment_type,
            "shipping_region": shipping_region,
            "order_status": order_status,
            "order_value": order_value
        }

        with st.spinner("Running 4-agent pipeline... (~60 seconds due to rate limits)"):
            try:
                start_time = time.time()
                result = run_support_resolution(ticket_text, order_context)
                elapsed = round(time.time() - start_time, 1)

                st.session_state["result"] = result
                st.session_state["elapsed"] = elapsed
                st.success(f"Analysis complete in {elapsed}s")

            except Exception as e:
                st.error(f"Pipeline error: {e}")

# ── DISPLAY RESULTS ───────────────────────────────────────────────────────────
if "result" in st.session_state:
    result = st.session_state["result"]
    output = result["final_output"]
    chunks = result["retrieved_chunks"]

    st.divider()
    st.subheader("Agent Pipeline Results")

    # compliance status badge
    if "COMPLIANCE_STATUS: APPROVED" in output:
        st.success("✅ COMPLIANCE STATUS: APPROVED")
    elif "COMPLIANCE_STATUS: NEEDS_REWRITE" in output:
        st.warning("⚠️ COMPLIANCE STATUS: NEEDS REWRITE")
    elif "COMPLIANCE_STATUS: ESCALATE" in output:
        st.error("🚨 COMPLIANCE STATUS: ESCALATE")

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("### Final Agent Output")
        st.text_area(
            "Full pipeline output",
            value=output,
            height=500
        )

    with col2:
        st.markdown("### Retrieved Policy Chunks")
        st.caption(f"Top {len(chunks)} chunks retrieved from ChromaDB")
        for i, chunk in enumerate(chunks):
            with st.expander(
                f"[{i+1}] {chunk['source_title']} — score: {chunk['relevance_score']}",
                expanded=(i == 0)
            ):
                st.markdown(f"**URL:** {chunk['source_url']}")
                st.markdown(f"**Chunk ID:** `{chunk['chunk_id']}`")
                st.text(chunk['text'][:400] + "...")

    # show order context used
    with st.expander("Order context used", expanded=False):
        st.json(result["order_context"])
