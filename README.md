DocuMind AI – Intelligent Document Analysis & Conversational AI

Overview

DocuMind AI is an AI-powered document assistant that helps users understand and interact with PDF documents. It extracts PDF text, generates summaries, answers questions using document content, and provides English voice reading.

Features

- PDF Upload and Text Extraction
- AI-Powered Document Summarization
- Chat with PDF using Retrieval-Augmented Generation (RAG)
- TF-IDF-Based Relevant Text Retrieval
- Source Page References
- English Text-to-Speech Voice Reading
- Downloadable AI Summaries
- SQLite-Based Chat History
- Interactive Streamlit Dashboard

Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Scikit-learn
- SQLite
- gTTS
- Pandas

Project Structure

DocuMind-AI/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
└── src/
    ├── __init__.py
    ├── pdf_processor.py
    ├── rag_engine.py
    ├── database.py
    └── voice_reader.py

Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd DocuMind-AI

2. Create a Virtual Environment

python -m venv venv

3. Activate the Environment

Windows:

venv\Scripts\activate

4. Install Dependencies

pip install -r requirements.txt

5. Configure Gemini API Key

Create a ".env" file in the main project folder:

GEMINI_API_KEY=your_gemini_api_key

Replace the placeholder with your own API key. Never upload this file to GitHub.

6. Run the Application

streamlit run app.py

How It Works

1. Upload a PDF document.
2. DocuMind AI extracts text from the PDF.
3. The document is divided into smaller text chunks.
4. TF-IDF and cosine similarity retrieve relevant text for a question.
5. Gemini AI generates an answer using the retrieved document context.
6. Users can generate and download summaries.
7. Users can listen to answers and summaries in English.
8. Chat questions and answers are saved in SQLite.

Applications

- Academic document analysis
- Research paper summarization
- Study material assistance
- Business document understanding
- PDF question answering

Future Enhancements

- Dense vector embeddings for improved retrieval
- Vector database integration
- Support for scanned PDFs using OCR
- Multi-document conversations
- Cloud deployment

Author

Keerthana N