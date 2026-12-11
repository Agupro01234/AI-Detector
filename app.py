
import streamlit as st
from detector import analyze_essay

st.set_page_config(
    page_title="AI Essay Detector",
    page_icon="🔍",
    layout="centered"
)

st.title("AI Essay Detector")

essay = st.text_area(
    "Paste your essay",
    height=250,
    placeholder="Paste your essay here..."
)

if st.button("Analyze Essay", type="primary"):

    if len(essay.split()) < 50:
        st.error("Please enter at least 50 words.")

    else:
        try:
            result = analyze_essay(essay)

            st.subheader("Results")

            st.metric("AI likelihood", f"{result['ai']}%")
            st.metric("Human likelihood", f"{result['human']}%")

        except Exception as error:
            st.error(f"Error: {error}")
