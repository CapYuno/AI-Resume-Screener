import streamlit as st
import pandas as pd
from dotenv import load_dotenv
import os
import sys

# Monkeypatch for Python < 3.10 to fix google-api-core issue
if sys.version_info < (3, 10):
    try:
        import importlib_metadata
        import importlib.metadata
        if not hasattr(importlib.metadata, "packages_distributions"):
            importlib.metadata.packages_distributions = importlib_metadata.packages_distributions
    except ImportError:
        pass

from screening import run_screening

# Load env variables
load_dotenv()

st.set_page_config(
    page_title="AI Resume Screener",
    layout="wide",
)

# Sidebar
st.sidebar.title("Job & Filters")

job_description = st.sidebar.text_area(
    "Job description",
    height=300,
    placeholder="Paste the Ascenturi job description here..."
)

min_years = st.sidebar.number_input("Min years experience", min_value=0, max_value=20, value=2)
location_keywords = st.sidebar.text_input("Location keywords (comma separated)", "Argentina,Brazil,Mexico,Colombia")
must_have_skills = st.sidebar.text_input("Must-have skills (comma separated)", "cold calling,CRM,English")
nice_to_have_skills = st.sidebar.text_input("Nice-to-have skills (comma separated)", "US clients,night shift")

filters = {
    "min_years_experience": min_years,
    "location_keywords": [s.strip() for s in location_keywords.split(",") if s.strip()],
    "must_have_skills": [s.strip() for s in must_have_skills.split(",") if s.strip()],
    "nice_to_have_skills": [s.strip() for s in nice_to_have_skills.split(",") if s.strip()],
}

# Main Areaq
st.title("AI Resume Screener")
st.caption("Built by Hassan Nawaz as a demo for Ascenturi – showing how I think about scalable, structured candidate screening.")

st.write("Upload a CSV of candidates, paste a job description, and let the copilot score, tag, and generate outreach + call scripts.")

uploaded_file = st.file_uploader("Upload candidates CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Raw candidates")
    st.dataframe(df, use_container_width=True)

    if st.button("Run Screening", type="primary", disabled=not job_description):
        with st.spinner("Screening candidates..."):
            # Run screening
            results_df = run_screening(df, job_description, filters)

        st.success("Screening complete!")
        
        if not results_df.empty:
            st.subheader("Scored candidates")

            # sort by fit_score
            results_df_sorted = results_df.sort_values(by="fit_score", ascending=False)
            
            # Metrics
            st.metric("Total candidates", len(results_df_sorted))
            col1, col2 = st.columns(2)
            col1.metric("Strong fits (80+)", (results_df_sorted["fit_score"] >= 80).sum())
            col2.metric("Maybes (60–79)", ((results_df_sorted["fit_score"] >= 60) & (results_df_sorted["fit_score"] < 80)).sum())

            # show a compact overview table
            st.dataframe(
                results_df_sorted[
                    ["name", "current_title", "location", "fit_score", "decision", "tags", "summary"]
                ],
                use_container_width=True,
            )

            # download
            csv_out = results_df_sorted.to_csv(index=False)
            st.download_button(
                "Download full results CSV",
                data=csv_out,
                file_name="screened_candidates.csv",
                mime="text/csv",
            )

            # detailed per-candidate view
            st.subheader("Details & Outreach")
            for _, row in results_df_sorted.iterrows():
                with st.expander(f"{row['name']} ({row['fit_score']}) - {row['decision']}"):
                    st.write("**Summary**")
                    st.write(row["summary"])

                    st.write("**Tags**")
                    st.write(", ".join(row["tags"]) if isinstance(row["tags"], list) else row["tags"])

                    st.write("**Outreach email (body)**")
                    st.code(row["outreach_email"], language="markdown")

                    st.write("**Call script**")
                    if isinstance(row["call_script"], list):
                        for item in row["call_script"]:
                            st.write(f"- {item}")
                    else:
                        st.write(row["call_script"])

                    st.write("**Concerns**")
                    if isinstance(row["concerns"], list):
                        for c in row["concerns"]:
                            st.write(f"- {c}")
                    else:
                        st.write(row["concerns"])
        else:
            st.warning("No candidates matched the pre-filters.")
