# Financial Document Q&A Assistant

This is a **web-based application** that allows users to upload financial documents (PDF, Excel, CSV), process the content, and ask natural language questions about the financial data. The app uses **Gemini API embeddings** and **LangChain** to provide accurate answers.

---

## **Features**

- Upload financial documents in **PDF, Excel, or CSV** format.
- Extract text and numerical data from documents.
- Generate **vector embeddings** using Gemini embedding models (`text-embedding-004`).
- Store document embeddings in **FAISS vector store** for fast retrieval.
- Interactive chat interface for **asking questions in natural language**.
- Handles **Income Statements, Balance Sheets, Cash Flow Statements**, and other common financial formats.
- Displays extracted data and answers in a clean, readable format.
- Provides **feedback on processing status** and errors.

---

## **Installation**

1. Clone the repository:

```bash
git clone <your_repo_url>
cd RAG_FINANCE_ASSIGNMENT
```


python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt

Set your **Gemini API key** in `.env`:

GOOGLE_API_KEY=your_gemini_api_key_here


## **Usage**

Run the Streamlit app:

<pre class="overflow-visible!" data-start="1602" data-end="1634"><div class="contain-inline-size rounded-2xl relative bg-token-sidebar-surface-primary"><div class="sticky top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>streamlit run app.py</span></span></code></div></div></pre>
