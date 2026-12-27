import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator")
st.title("Language Translator")

@st.cache_data
def languages():
    return GoogleTranslator().get_supported_languages(as_dict=True)

langs = languages()
names = [n.title() for n in langs]
code = {n.title(): c for n, c in langs.items()}

left, right = st.columns(2)
source = left.selectbox("From", ["Auto detect"] + names)
target = right.selectbox("To", names, index=names.index("Tamil"))
text = st.text_area("Text to translate", max_chars=4500, height=160)

if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Enter some text first.")
    else:
        try:
            src = "auto" if source == "Auto detect" else code[source]
            result = GoogleTranslator(source=src, target=code[target]).translate(text)
            st.subheader("Translation")
            st.code(result, language=None, wrap_lines=True)  # has a copy button
        except Exception as e:
            st.error(f"Translation failed: {e}")
