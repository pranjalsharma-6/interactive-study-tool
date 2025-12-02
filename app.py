import os
import textwrap

import streamlit as st
from openai import OpenAI
from PyPDF2 import PdfReader
from youtube_transcript_api import YouTubeTranscriptApi

# ---------- CONFIG ----------

# IDs from your assignment links
VIDEO_IDS = {
    "Video 1 (playlist video)": "EcI9IjJvICI",
    "Video 2 (Z_S0VA4jKes)": "Z_S0VA4jKes",
}

PDF_PATH = "chapter.pdf"

# Choose a model that exists in your account
OPENAI_MODEL = "gpt-4.1-mini"

# ---------- INIT CLIENT ----------

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY not set. Please set it as an environment variable."
        )
    return OpenAI(api_key=api_key)

client = get_client()

# ---------- DATA LOADING ----------

@st.cache_data(show_spinner="Reading chapter PDF...")
def load_pdf_text(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    pages = []
    for page in reader.pages:
        try:
            pages.append(page.extract_text() or "")
        except Exception:
            pages.append("")
    return "\n\n".join(pages)

@st.cache_data(show_spinner="Fetching YouTube transcripts...")
def load_video_transcripts(video_ids: dict) -> dict:
    transcripts = {}
    for title, vid in video_ids.items():
        try:
            raw = YouTubeTranscriptApi.get_transcript(vid, languages=["en"])
            text = " ".join([c["text"] for c in raw])
            transcripts[title] = text
        except Exception as e:
            transcripts[title] = f"Transcript not available. Error: {e}"
    return transcripts

chapter_text = load_pdf_text(PDF_PATH)
video_transcripts = load_video_transcripts(VIDEO_IDS)

# ---------- LLM HELPERS ----------

def call_llm(system_prompt: str, user_prompt: str) -> str:
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,
    )
    return resp.choices[0].message.content.strip()

def chunk_text(text: str, max_chars: int = 6000):
    text = text.replace("\n", " ")
    return textwrap.wrap(text, max_chars)

# ---------- MODES ----------

def teacher_student_dialogue(question: str, history: list):
    context_snippet = chapter_text[:4000]

    system_msg = (
        "You are a friendly economics teacher explaining concepts to an undergraduate "
        "student. Use simple language, everyday examples, and keep answers exam-oriented. "
        "Whenever you answer, format it as a dialogue between Student and Teacher, "
        "like a script, with short turns.\n\n"
        "Use the provided chapter and video context as your main source."
    )

    user_msg = f"""
Here is a chunk from the chapter and videos:

[CHAPTER SNIPPET]
{context_snippet}

Based on this and your general economics knowledge,
simulate a short teacher–student dialogue where:

- Student asks: "{question}"
- Teacher answers step by step
- Include 4–8 turns (Student/Teacher alternating)
- Highlight any exam tips at the end as 'Exam Tip:' lines.
"""

    answer = call_llm(system_msg, user_msg)
    return answer

def summarize_video(video_title: str):
    transcript = video_transcripts.get(video_title, "")

    if "Transcript not available" in transcript or not transcript.strip():
        return "Transcript not available for this video."

    chunks = chunk_text(transcript, max_chars=5000)
    partial_summaries = []

    for i, ch in enumerate(chunks, start=1):
        system_msg = (
            "You are an expert economics tutor. Summarize the given video segment "
            "in bullet points for quick revision. Focus on key concepts, formulas, "
            "and definitions useful for exams."
        )
        user_msg = f"Video: {video_title}\nSegment {i} of {len(chunks)}:\n{ch}"
        part = call_llm(system_msg, user_msg)
        partial_summaries.append(part)

    combined = "\n\n".join(partial_summaries)
    system_msg = (
        "You are an economics teacher creating revision notes from partial summaries. "
        "Combine them into:\n"
        "1. A clear overall summary (short paragraphs or bullets)\n"
        "2. A section 'Important Exam Points' with point-wise tips\n"
        "3. A section 'Possible Exam Questions' with 4–6 questions."
    )
    final_summary = call_llm(system_msg, combined)
    return final_summary

# ---------- STREAMLIT UI ----------

st.set_page_config(page_title="Interactive Study Tool", layout="wide")

st.title("📚 Interactive Economics Study Tool (NotebookLM-Inspired)")

st.markdown(
    """
This tool uses your **economics chapter PDF** and the given **YouTube videos**.

It supports:

1. **Audio-style Teacher–Student Dialogue** – type your doubt and see a conversation.
2. **Video Summaries & Exam Tips** – choose a video to get a concise overview.
"""
)

tab1, tab2 = st.tabs(["🧑‍🏫 Dialogue Mode", "🎥 Video Summaries"])

# --- TAB 1: Dialogue Mode ---

with tab1:
    st.header("Teacher–Student Dialogue Mode")

    st.markdown(
        "Ask any question from the chapter / videos. The answer will appear as a "
        "**scripted dialogue** between Student and Teacher."
    )

    user_question = st.text_input(
        "Type your question here:",
        placeholder="e.g., What is the law of demand and why does the demand curve slope downwards?",
    )

    if st.button("Generate Dialogue"):
        if user_question.strip():
            with st.spinner("Generating teacher–student conversation..."):
                dialogue = teacher_student_dialogue(user_question.strip(), [])
            st.markdown("### Dialogue")
            st.write(dialogue)
        else:
            st.warning("Please enter a question first.")

# --- TAB 2: Video Summaries ---

with tab2:
    st.header("Video Summaries & Exam Tips")

    video_title = st.selectbox(
        "Select a video from the assignment:",
        list(VIDEO_IDS.keys()),
    )

    if st.button("Generate Video Summary"):
        with st.spinner("Summarizing video transcript..."):
            summary = summarize_video(video_title)

        st.markdown(f"### Summary for {video_title}")
        st.write(summary)

st.sidebar.header("Sources Loaded")
st.sidebar.success(f"✅ Chapter loaded from: {PDF_PATH}")
st.sidebar.write("✅ YouTube videos:")
for vt in VIDEO_IDS:
    st.sidebar.write(f"- {vt}")

st.sidebar.info(
    "Tip: You can extend this app by adding more chapters/videos and improving the "
    "retrieval logic using embeddings."
)
