import os
import tempfile
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

st.title("📊 Financial Document Q&A — Gemini + LangChain")

uploaded_file = st.file_uploader(
    "Upload a Financial Document (PDF, Excel, CSV)",
    type=["pdf", "xlsx", "csv"]
)
query = st.text_input("Enter your financial query:")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix="." + uploaded_file.name.split(".")[-1]) as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    docs = []
    if uploaded_file.name.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        docs = loader.load()
    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(file_path)
        docs = [str(row.to_dict()) for _, row in df.iterrows()]
        docs = ["Row Data: " + d for d in docs]
    elif uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(file_path)
        docs = [str(row.to_dict()) for _, row in df.iterrows()]
        docs = ["Row Data: " + d for d in docs]
    if docs:
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        if isinstance(docs[0], str):
            split_docs = text_splitter.create_documents(docs)
        else:
            split_docs = text_splitter.split_documents(docs)
            embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=GOOGLE_API_KEY
        )
        vectorstore = FAISS.from_documents(split_docs, embeddings)
        retriever = vectorstore.as_retriever()
        st.session_state["retriever"] = retriever
        st.success("✅ Document processed and stored in vector database")

if query and "retriever" in st.session_state:
    llm = ChatGoogleGenerativeAI(
        model="models/gemini-1.5-flash",
        temperature=0.3,
        google_api_key=GOOGLE_API_KEY
    )
    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=st.session_state["retriever"])

    with st.spinner("Processing query..."):
        response = qa_chain.run(query)
    st.subheader("Answer:")
    st.write(response)
