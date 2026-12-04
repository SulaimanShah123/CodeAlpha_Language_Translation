import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="AI Language Translator", page_icon="🌍", layout="centered")
st.title("🌍 AI Language Translation Tool")
st.caption("Translate text between languages using an online translation service.")

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en", "Urdu": "ur", "Arabic": "ar", "French": "fr",
    "German": "de", "Spanish": "es", "Chinese (Simplified)": "zh-CN",
    "Hindi": "hi", "Turkish": "tr", "Pashto": "ps", "Japanese": "ja",
    "Korean": "ko", "Italian": "it", "Portuguese": "pt", "Russian": "ru"
}

with st.form("translation_form"):
    text = st.text_area("Enter text", height=170, placeholder="Type or paste text here...")
    c1, c2 = st.columns(2)
    with c1:
        source_name = st.selectbox("Source language", list(LANGUAGES.keys()))
    with c2:
        target_name = st.selectbox(
            "Target language",
            [x for x in LANGUAGES if x != "Auto Detect"],
            index=1
        )
    submitted = st.form_submit_button(
        "Translate", type="primary", use_container_width=True
    )

if submitted:
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            source = LANGUAGES[source_name]
            target = LANGUAGES[target_name]
            translated = GoogleTranslator(
                source=source, target=target
            ).translate(text.strip())

            st.subheader("Translated text")
            st.text_area("Result", value=translated or "", height=170)
            st.success("Translation completed.")
        except Exception as exc:
            st.error(f"Translation could not be completed: {exc}")
            st.info(
                "Check your internet connection and try again. "
                "Very long text may need to be split into smaller parts."
            )

st.divider()
st.caption("CodeAlpha AI Task 1 • Language Translation Tool")
