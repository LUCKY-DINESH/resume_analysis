# 🎓 SmartStudy AI

SmartStudy AI is an intelligent, high-performance study assistant powered by **Streamlit**, **Google Gemini AI**, and **Local FAISS Vector Search**. 

It allows students and professionals to upload multiple PDF documents (like lecture notes, textbooks, or research papers) and interact with them in real-time. The application dynamically reads the content, breaks it down, and uses Retrieval-Augmented Generation (RAG) to accurately answer questions, summarize long texts, and even predict potential exam questions.

---

## 🌟 What It Is Doing (Features)

- **Multi-PDF Support:** Upload multiple PDFs concurrently and process them into one single structured AI knowledge base.
- **RAG-Powered Q&A:** Ask doubts directly pertaining to your documents. The application searches for the exact context and uses Gemini AI to give you a clear, student-friendly answer.
- **Auto-Summarization:** Instantly generate comprehensive bullet-point summaries of your uploaded materials.
- **Quiz Generator:** Automatically creates 5-question Multiple Choice Quizzes (MCQs) to test your knowledge against the study materials.
- **Exam Predictor:** Analyzes your notes and generates the 10 most probable exam questions the professor might ask.
- **Voice Tutor (Text-to-Speech):** Converts generated AI answers into audio playback so you can listen while you learn.
- **Session History:** Keeps a log of your questions and answers during your active session.

---

## ⚙️ How It Works (Workflow Architecture)

1. **Document Ingestion:** The user uploads PDF files through the Streamlit interface. `PyMuPDF` reads and parses all textual data directly from the pages.
2. **Chunking & Indexing:** Because large texts cannot fit into AI prompts all at once, the text is split into chunks of roughly 500 characters. 
3. **Vector Embeddings:** A local Hugging Face model (`sentence-transformers/all-MiniLM-L6-v2`) converts these text chunks into high-dimensional map coordinates (vectors).
4. **FAISS Database:** These vectors are loaded into a FAISS index, a highly optimized memory component that allows for near-instant semantic searching.
5. **Generative Processing:** Based on user selection:
   - **For Doubts:** User query is calculated as a vector, similar chunks are retrieved from FAISS, and Gemini AI reads the retrieved context to answer the question accurately without hallucination.
   - **For Summary/Quiz/Exams:** Gemini AI directly parses chunked windows of your document using strict prompt instructions to output specific educational content.

### Flowchart

```mermaid
graph TD
    A[User Uploads PDFs] -->|Click 'Process PDFs'| B[Extract Text via PyMuPDF]
    B --> C[Split Text into 500-char Chunks]
    
    subgraph Vector Generation & Indexing
    C --> D[Generate Embeddings array <br> *sentence-transformers*]
    D --> E[(Store in FAISS Vector Database)]
    end
    
    E --> F[User Selects Action Feature]
    
    F -->|Ask Doubts| G[Search FAISS for nearest Context matching Query]
    G --> H[Inject Context into Google Gemini AI]
    H --> I[Output Text & generate specific <br> *gTTS* Audio playback]
    
    F -->|Generate Summary| J[Gemini AI Summarizes Docs]
    F -->|Generate Quiz| K[Gemini AI Builds MCQs]
    F -->|Predict Exam Questions| L[Gemini AI Predicts Possible Questions]
```

---

## 🚀 Execution & Setup Commands

To get this project running properly on your local Windows machine, follow the steps below.

### 1. Requirements
Ensure you have Python installed. You also need a **Gemini API Key** from Google AI Studio. 
Create an `.env` file in the root directory and add your key:
```env
GEMINI_API_KEY=your_google_api_key_here
```

### 2. Environment Setup (Recommended)
It is highly recommended to run this inside a virtual environment to prevent package conflicts. First, open your terminal (Command Prompt or PowerShell) in the project directory:

```powershell
# Create a virtual environment named 'myenv'
python -m venv myenv

# Activate the virtual environment (Windows)
myenv\Scripts\activate
```

### 3. Install Dependencies
With your environment active, install all required packages:

```powershell
pip install -r requirements.txt
```
> Note: If you face permission errors downloading the local caching models later, ensure your workspace is outside protected system folders, as `SentenceTransformer` stores local model caches inside your `.hf_cache` folder implicitly.

### 4. Run the Application
Start the Streamlit development server:

```powershell
streamlit run app.py
```
*The app will automatically open a new tab in your default browser at `http://localhost:8501`.*