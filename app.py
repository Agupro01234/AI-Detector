import streamlit as st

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
        st.warning(
            "The machine-learning model has not been connected yet."
        )
