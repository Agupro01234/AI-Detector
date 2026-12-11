import streamlit as st
from detector import analyze_essay

st.set_page_config(
    page_title="AI Essay Detector",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 AI Essay Detector")
st.subheader("Analyze your essay")

st.write(
    "Paste your essay below to analyze writing patterns "
    "that may be associated with AI-generated text."
)

essay = st.text_area(
    "Your essay:",
    height=250,
    placeholder="Paste at least 50 words here..."
)

if st.button("Analyze Essay", type="primary"):
    if len(essay.split()) < 50:
        st.warning("Please enter at least 50 words.")
    else:
        with st.spinner("Analyzing your essay..."):
            try:
                result = analyze_essay(essay)
                st.success("Analysis complete!")
                st.subheader("Results")

                if isinstance(result, dict):
                    for key, value in result.items():
                        st.write(
                            f"**{key.replace('_', ' ').title()}:** {value}"
                        )
                else:
                    st.write(result)

                st.caption(
                    "AI detection is probabilistic. Results are not "
                    "proof that an essay was written by AI."
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
