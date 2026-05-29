"""SLS ResearchOS — AG2 Multi-Agent Life Science Research Assistant.

Streamlit web app: users describe a product idea, agents research it in parallel,
and a starter dossier is generated.
"""

import asyncio
import os
import sys
from pathlib import Path

import streamlit as st

# Ensure we can import agents/
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv

load_dotenv()

# ---- Page config ----
st.set_page_config(
    page_title="Summit ResearchOS",
    page_icon="🧬",
    layout="wide",
)

# ---- App ----
st.title("🧬 Summit ResearchOS")
st.markdown(
    "**Turn one product idea into a research-backed, regulatory-aware, lab-ready starter dossier.**"
)

# Sidebar
with st.sidebar:
    st.markdown("### How it works")
    st.markdown(
        """
1. Describe your product idea
2. 3 AG2 agents research in parallel:
   - 📚 Literature Researcher
   - ⚖️ Regulatory Checker
   - 🔬 Lab Planner
3. Coordinator synthesizes a starter dossier
        """
    )

    with st.expander("Example ideas"):
        st.markdown(
            """
- "I want to develop a brain health supplement using Rhodiola for the U.S. market."
- "Create a sleep aid gummy with melatonin, L-theanine, and magnesium for the EU market."
- "Develop a joint health powder with collagen, glucosamine, and vitamin D3."
- "Formulate an energy drink with natural caffeine, taurine, and B-vitamins."
            """
        )

# Main input
product_idea = st.text_area(
    "Describe your product idea:",
    placeholder="e.g., I want to develop a brain health supplement using Rhodiola for the U.S. market.",
    height=100,
)

col1, col2 = st.columns([1, 5])
with col1:
    run_button = st.button("🚀 Generate Dossier", type="primary", disabled=not product_idea)

# Results area
if run_button and product_idea:
    # Status placeholders
    status_ph = st.empty()
    progress_bar = st.progress(0)

    try:
        # Suppress httpx proxy warnings
        os.environ["NO_PROXY"] = "*"
        os.environ["no_proxy"] = "*"

        from agents.pipeline import run_research

        status_ph.info("🧪 Agents are researching in parallel (Literature, Regulatory, Lab)...")
        progress_bar.progress(30)

        result = asyncio.run(run_research(product_idea))

        progress_bar.progress(100)
        status_ph.success("✅ Dossier generated successfully!")

        # Display the dossier
        st.markdown("---")
        st.markdown("## 📋 Starter Dossier")
        st.markdown(result["dossier"])

        # Expandable sections for individual agent outputs
        with st.expander("📚 Literature Research (raw)"):
            st.markdown(result.get("literature", "N/A"))
        with st.expander("⚖️ Regulatory Assessment (raw)"):
            st.markdown(result.get("regulatory", "N/A"))
        with st.expander("🔬 Lab Development Plan (raw)"):
            st.markdown(result.get("lab_plan", "N/A"))

        # Download button
        st.download_button(
            label="📥 Download Dossier (Markdown)",
            data=result["dossier"],
            file_name="starter_dossier.md",
            mime="text/markdown",
        )

    except Exception as e:
        progress_bar.progress(0)
        status_ph.error(f"An error occurred: {e}")
        st.exception(e)

elif run_button and not product_idea:
    st.warning("Please describe your product idea first.")

# Footer
st.markdown("---")
st.markdown(
    "Built with AG2 Beta · DeepSeek API · Streamlit  · Forked from Summit-Life-Science ResearchOS"
)
