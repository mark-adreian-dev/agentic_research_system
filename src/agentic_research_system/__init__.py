
import streamlit as st
import subprocess
import sys
from pathlib import Path
import os
import certifi
from agentic_research_system.features.pipeline.pipeline import research_pipeline
os.environ["SSL_CERT_FILE"] = certifi.where()

def main() -> None:
  


    st.set_page_config(
        page_title="Agentic Research System",
        page_icon="🔬",
        layout="wide"
    )

    st.title("🔬 Agentic Research System")
    st.caption("AI-powered research using specialized AI agents.")

    st.divider()

    # Research input
    with st.form("research_form"):
        topic = st.text_area(
            "What would you like to research?",
            placeholder="e.g. The impact of AI on the job market in 2026",
            height=100
        )

        submitted = st.form_submit_button(
            "🚀 Start Research",
            type="primary"
        )

    if submitted:
        if not topic.strip():
            st.warning("Please enter a research topic.")
            return

        try:
            with st.spinner("🔎 Research agents are working..."):
                result = research_pipeline(topic=topic)

            st.success("Research completed successfully!")

            # Research results
            st.divider()

            tab1, tab2, tab3, tab4 = st.tabs([
                "📄 Research Report",
                "🧐 Critic Review",
                "🔎 Search Results",
                "📚 Scraped Content"
            ])

            with tab1:
                st.markdown(result.get("report", "No report generated."))

                st.download_button(
                    "📥 Download Report",
                    data=result.get("report", ""),
                    file_name="research_report.md",
                    mime="text/markdown"
                )

            with tab2:
                st.markdown(result.get("feedback", "No feedback generated."))

            with tab3:
                st.markdown(result.get("search_results", "No search results."))

            with tab4:
                st.markdown(result.get("scraped_content", "No scraped content."))

        except Exception as e:
            st.error(f"Research failed: {str(e)}")


if __name__ == "__main__":
    main()
