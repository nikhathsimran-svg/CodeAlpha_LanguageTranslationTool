
import streamlit as st
from deep_translator import MyMemoryTranslator
from gtts import gTTS
import tempfile
import os

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Language Translation Tool")
st.markdown("### CodeAlpha AI Internship - Task 1")
st.markdown("---")

# MyMemory language codes
languages = {
    "English": "en-GB",
    "Hindi": "hi-IN",
    "Spanish": "es-ES",
    "French": "fr-FR",
    "German": "de-DE",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja-JP",
    "Korean": "ko-KR",
    "Arabic": "ar-SA",
    "Russian": "ru-RU",
    "Portuguese": "pt-PT",
    "Italian": "it-IT",
    "Bengali": "bn-IN",
    "Tamil": "ta-IN",
    "Telugu": "te-IN",
    "Marathi": "mr-IN",
    "Gujarati": "gu-IN"
}

# gTTS language codes
tts_languages = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Gujarati": "gu"
}

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

# Text input
text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type something here..."
)

col1, col2 = st.columns(2)

with col1:
    translate_btn = st.button(
        "Translate",
        type="primary",
        use_container_width=True
    )

with col2:
    clear_btn = st.button(
        "Clear",
        use_container_width=True
    )

if clear_btn:
    st.session_state["input_text"] = ""
    st.rerun()

# Translation
if translate_btn:

    if not text.strip():
        st.warning("⚠️ Please enter some text to translate.")

    elif source_lang == target_lang:
        st.warning("Please select different languages.")

    else:
        try:
            with st.spinner("Translating..."):

                translator = MyMemoryTranslator(
                    source=languages[source_lang],
                    target=languages[target_lang]
                )

                translated_text = translator.translate(text)

            if translated_text:

                st.success("✅ Translation Successful!")

                st.markdown("### Translated Text:")
                st.info(translated_text)

                st.code(translated_text, language=None)

                # Text to Speech
                st.markdown("### 🔊 Listen to Translation")

                try:
                    tts = gTTS(
                        text=translated_text,
                        lang=tts_languages[target_lang]
                    )

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".mp3"
                    ) as fp:
                        temp_file = fp.name

                    try:
                        tts.save(temp_file)

                        with open(temp_file, "rb") as audio:
                            st.audio(
                                audio.read(),
                                format="audio/mp3"
                            )
                    finally:
                        if os.path.exists(temp_file):
                            os.remove(temp_file)

                except Exception as e:
                    st.warning(
                        f"Text-to-Speech unavailable: {e}"
                    )

            else:
                st.error("Translation failed. Please try again.")

        except Exception as e:
            st.error(f"❌ Error occurred: {e}")

st.markdown("---")
st.caption("Built with ❤️ for CodeAlpha AI Internship")
