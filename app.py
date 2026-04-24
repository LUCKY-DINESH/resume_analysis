import streamlit as st
import os
from google import genai

from dotenv import load_dotenv

from modules.pdf_utils import extract_text_from_pdf
from modules.rag_engine import split_text, build_index, search_chunks
from modules.prompts import ask_prompt, summary_prompt, quiz_prompt, exam_prompt
from modules.voice import make_audio
from modules.history import init_history, add_history

# Load env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.set_page_config(page_title="SmartStudy AI", layout="wide")
st.title("🎓 SmartStudy AI")

init_history()

if "is_processed" not in st.session_state:
    st.session_state.is_processed = False
if "full_text" not in st.session_state:
    st.session_state.full_text = ""
if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "index" not in st.session_state:
    st.session_state.index = None

# Upload PDFs
files = st.sidebar.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if files:
    if st.sidebar.button("Process PDFs"):
        with st.spinner("Analyzing documents..."):
            full_text = ""
            for file in files:
                file.seek(0)
                full_text += extract_text_from_pdf(file)
            
            st.session_state.full_text = full_text
            chunks = split_text(full_text)
            st.session_state.index, st.session_state.chunks = build_index(chunks)
            st.session_state.is_processed = True
            st.sidebar.success("PDFs Processed successfully!")

if st.session_state.is_processed:
    option = st.sidebar.selectbox(
        "Choose Feature",
        ["Ask Doubts", "Summary", "Quiz", "Exam Questions", "History"]
    )

    if option == "Ask Doubts":
        q = st.text_input("Ask Question")
        if st.button("Answer") and q:
            with st.spinner("Thinking..."):
                context = search_chunks(st.session_state.index, st.session_state.chunks, q)
                prompt = ask_prompt(context, q)

                res = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                ans = res.text

                st.write(ans)
                audio = make_audio(ans)
                st.audio(audio)
                add_history(q, ans)

    elif option == "Summary":
        if st.button("Generate Summary"):
            with st.spinner("Generating..."):
                context = st.session_state.full_text[:4000]
                res = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=summary_prompt(context)
                )
                st.write(res.text)

    elif option == "Quiz":
        if st.button("Generate Quiz"):
            with st.spinner("Generating..."):
                context = st.session_state.full_text[:4000]
                res = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=quiz_prompt(context)
                )
                st.write(res.text)

    elif option == "Exam Questions":
        if st.button("Predict Questions"):
            with st.spinner("Generating..."):
                context = st.session_state.full_text[:4000]
                res = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=exam_prompt(context)
                )
                st.write(res.text)

    elif option == "History":
        if not st.session_state.history:
             st.write("No history available yet.")
        for item in st.session_state.history:
            st.write("Q:", item["question"])
            st.write("A:", item["answer"])
            st.write("---")
else:
    if not files:
        st.session_state.is_processed = False
    st.info("Upload PDFs and click 'Process PDFs' to start.")