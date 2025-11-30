import streamlit as st
from orchestrator.agent_graph import run_pipeline
from providers.audio import audio_to_text_local
from pathlib import Path
import tempfile, os

st.set_page_config(page_title='Meeting Copilot Demo', layout='wide')
st.title('Agentic Meeting Operations Copilot — Local Demo (Enhanced)')

col1, col2 = st.columns([2,1])

with col1:
    st.header("Input")

    transcript = st.text_area("Paste meeting transcript", height=220)

    st.markdown("### Upload audio (WAV/MP3/M4A)")
    audio_file = st.file_uploader("Choose an audio file", type=["wav","mp3","m4a","flac"])

    if st.button("Simulate Microphone 🎤"):
        transcript = """Alice: Let's finalize scope for Q4 product launch.
Bob: I'll own the UX designs and present next Wednesday.
Carol: Should the budget be $50k or $75k?
Alice: Let's go with $75k."""
        st.success("Loaded simulated mic transcript.")

    if audio_file:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=audio_file.name)
        tmp.write(audio_file.read())
        tmp.flush()

        st.info("Transcribing locally…")
        text = audio_to_text_local(tmp.name)

        if text:
            st.success("Local transcription complete!")
            transcript = text
        else:
            st.warning("Local transcription unavailable. Install Whisper or SpeechRecognition.")

        os.unlink(tmp.name)

    if st.button("Run pipeline"):
        if not transcript.strip():
            st.error("Please input a transcript.")
        else:
            with st.spinner("Running agents…"):
                result = run_pipeline(transcript)

            st.subheader("Summary")
            st.json(result["notes"])
            st.subheader("Actions")
            st.json(result["actions"])
            st.subheader("Decisions")
            st.json(result["decisions"])
            st.subheader("Evaluator Report")
            st.json(result["eval"])
            st.subheader("Workflow (Mocked)")
            st.json(result["created"])

with col2:
    st.markdown("## LLM Options")
    st.markdown("""
    - Default: **Dummy LLM** (Offline)
    - Optional: OpenAI (install `openai`)
    - Optional: Gemini (install `google-generative-ai`)
    
    Set in `.env`:
    ```
    LLM_PROVIDER=openai OR gemini
    LLM_API_KEY=your_key
    ```
    """)
    st.markdown("## Audio")
    st.markdown("""
    Install local transcription:
    ```
    pip install whisper
    # OR
    pip install SpeechRecognition pocketsphinx
    ```
    """)
