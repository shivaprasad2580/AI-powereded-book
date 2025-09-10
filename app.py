import streamlit as st
from rewrite import rewrite_text
from audio import generate_audio

st.set_page_config(page_title="EchoVerse", page_icon="🎧")
st.title("🎧 EchoVerse: AI Audiobook Generator")

text_input = st.text_area("📘 Paste your text here", height=200)
tone = st.selectbox("🎭 Choose a tone", ["Neutral", "Suspenseful", "Inspiring"])
voice = st.selectbox("🗣️ Choose a voice", ["Lisa", "Michael", "Allison"])

if st.button("🚀 Generate Audiobook"):
    with st.spinner("Rewriting text..."):
        rewritten = rewrite_text(text_input, tone)

    st.subheader("📝 Original vs Rewritten")
    col1, col2 = st.columns(2)
    col1.markdown("**Original Text**")
    col1.write(text_input)
    col2.markdown(f"**{tone} Tone**")
    col2.write(rewritten)

    with st.spinner("Generating audio..."):
        audio_file = generate_audio(rewritten, voice=voice)

    st.audio(audio_file, format="audio/wav")
    with open(audio_file, "rb") as f:
        st.download_button("⬇️ Download Audio", f, file_name="echoverse.wav")
