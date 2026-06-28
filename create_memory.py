from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

print("Loading pdf...")

loader = PyPDFLoader("data/Medical_book.pdf")
documents = loader.load()

print(len(documents))


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50
)

chunks = text_splitter.split_documents(documents)
print(len(chunks))

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

print("Creating FAISS index..")

db = FAISS.from_documents(
    documents=chunks,
    embedding=embedding
)

db.save_local("faiss_index")

print("print faiss index created successfuly")