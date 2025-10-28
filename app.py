import streamlit as st
import os
from modules.video_utils import extract_audio_from_video
from modules.transcription import transcribe_audio
from modules.summarization import summarize_text
from modules.action_items import extract_action_items

os.environ["FFMPEG_BINARY"] = r"C:\Users\pande\OneDrive\Desktop\ffmpeg-8.0-full_build\bin"

st.title("📝 AI Meet Summary")

# Upload video
uploaded_video = st.file_uploader("📂 Upload your meeting video", type=["mp4", "mov", "avi", "mkv"])

if uploaded_video:
    # Save uploaded video to a temp file
    video_path = os.path.join("temp_video.mp4")
    with open(video_path, "wb") as f:
        f.write(uploaded_video.read())
    
    st.success("✅ Video uploaded successfully!")

    # Extract audio
    with st.spinner("🎵 Extracting audio from video..."):
        audio_path = extract_audio_from_video(video_path, "temp_audio.wav")
    st.audio(audio_path)
    st.success("✅ Audio extracted")

    # Transcribe audio
    with st.spinner("🗣️ Transcribing audio..."):
        transcript = transcribe_audio(audio_path)
    st.subheader("📜 Transcript")
    st.text_area("Transcript", transcript, height=200)

    # Summarize
    with st.spinner("✍️ Generating summary..."):
        summary = summarize_text(transcript)
    st.subheader("📝 Summary")
    st.write(summary)

    # Action items
    with st.spinner("📌 Extracting action items..."):
        actions = extract_action_items(transcript)
    st.subheader("✅ Action Items")
    for i, action in enumerate(actions, 1):
        st.write(f"{i}. {action}")

    # --------------------------
    # 🔹 Export Section
    # --------------------------
    st.subheader("📂 Export Results")

    # Combine everything into text
    export_text = f"""
    📝 Meeting Summary Export

    📜 Transcript:
    {transcript}

    📝 Summary:
    {summary}

    ✅ Action Items:
    """ + "\n".join([f"{i+1}. {a}" for i, a in enumerate(actions)])

    # Download as TXT
    st.download_button(
        label="⬇️ Download as TXT",
        data=export_text,
        file_name="meeting_summary.txt",
        mime="text/plain"
    )

    # Download as DOCX
    from docx import Document
    doc = Document()
    doc.add_heading("📝 Meeting Summary Export", level=1)

    doc.add_heading("📜 Transcript", level=2)
    doc.add_paragraph(transcript)

    doc.add_heading("📝 Summary", level=2)
    doc.add_paragraph(summary)

    doc.add_heading("✅ Action Items", level=2)
    for i, action in enumerate(actions, 1):
        doc.add_paragraph(f"{i}. {action}")

    doc_path = "meeting_summary.docx"
    doc.save(doc_path)

    with open(doc_path, "rb") as f:
        st.download_button(
            label="⬇️ Download as DOCX",
            data=f,
            file_name="meeting_summary.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
