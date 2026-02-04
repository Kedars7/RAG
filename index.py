from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

pdf_path = Path(__file__).parent / "your_document.pdf"

# Load PDF document
loader = PyPDFLoader(file_path=pdf_path)
docs =  loader.load()

# Split document into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400    #so that every new chunk has some context from previous chunk
)

chunks = text_splitter.split_documents(documents=docs)

# Vector embedding and storage logic goes here
# OpenAI Embeddings can be used if needed
# embedding_model = OpenAIEmbeddings(
#     model="text-embedding-3-large"
# )

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001"
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("Embedding and storage complete.")
