# RAG-based PDF Question Answering System

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about PDF documents. The system uses vector embeddings to retrieve relevant context and GPT-4 to generate accurate answers with page references.

## Features

- 📄 PDF document processing and indexing
- 🔍 Semantic search using vector embeddings
- 🤖 AI-powered answers with GPT-4
- 📍 Page number references for source verification
- 🚀 Fast vector similarity search with Qdrant
- 🐳 Docker-based vector database setup

## Architecture

The system consists of two main components:

1. **Indexing Pipeline** (`index.py`): Processes PDF documents, splits them into chunks, generates embeddings, and stores them in Qdrant vector database
2. **Chat Interface** (`chat.py`): Accepts user queries, retrieves relevant context from the vector store, and generates responses using OpenAI's GPT-4

## Tech Stack

- **LangChain**: Document processing and vector store integration
- **Qdrant**: Vector database for similarity search
- **Google Generative AI**: Text embeddings (embedding-001 model)
- **OpenAI GPT-4**: Language model for answer generation
- **Docker**: Vector database containerization

## Prerequisites

- Python 3.8+
- Docker and Docker Compose
- OpenAI API key
- Google API key (for embeddings)

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd rag
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   GOOGLE_API_KEY=your_google_api_key_here
   ```

4. **Start Qdrant vector database**
   ```bash
   docker-compose up -d
   ```

## Usage

### 1. Index Your PDF Document

First, place your PDF file in the project directory and update the file path in `index.py`:

```python
pdf_path = Path(__file__).parent / "your_document.pdf"
```

Then run the indexing script:

```bash
python index.py
```

This will:
- Load the PDF document
- Split it into chunks (1000 characters with 400 character overlap)
- Generate embeddings using Google's embedding-001 model
- Store the embeddings in Qdrant vector database

### 2. Ask Questions

Once indexing is complete, start the chat interface:

```bash
python chat.py
```

Enter your question when prompted, and the system will:
- Search for relevant document chunks
- Retrieve context with page numbers
- Generate an AI-powered answer
- Provide page references for verification

## Configuration

### Chunk Settings

In `index.py`, you can adjust the text splitting parameters:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Size of each chunk
    chunk_overlap=400     # Overlap between chunks for context preservation
)
```

### Vector Database

The Qdrant vector database runs on `localhost:6333`. You can modify the connection settings in both scripts:

```python
url="http://localhost:6333"
collection_name="learning_rag"
```

### Embedding Model

The project uses Google's embedding-001 model. To switch to OpenAI embeddings, uncomment the relevant code in `index.py`:

```python
from langchain_openai import OpenAIEmbeddings

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)
```

## Project Structure

```
rag/
├── chat.py              # Chat interface for querying
├── index.py             # PDF indexing and embedding pipeline
├── docker-compose.yml   # Qdrant vector database setup
├── .env                 # Environment variables (create this)
├── AI_UNIT_I.pdf        # Your PDF document
└── README.md            # This file
```

## Dependencies

Create a `requirements.txt` file with:

```txt
langchain
langchain-community
langchain-google-genai
langchain-qdrant
langchain-text-splitters
openai
python-dotenv
pypdf
```

## How It Works

### Indexing Phase

1. PDF is loaded using `PyPDFLoader`
2. Document is split into overlapping chunks
3. Each chunk is converted to a vector embedding
4. Embeddings are stored in Qdrant with metadata (page number, source)

### Query Phase

1. User enters a question
2. Question is embedded using the same model
3. Similar chunks are retrieved via vector similarity search
4. Retrieved context is formatted with page numbers
5. GPT-4 generates an answer based on the context
6. User receives answer with page references

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [LangChain](https://www.langchain.com/) for the RAG framework
- [Qdrant](https://qdrant.tech/) for the vector database
- [OpenAI](https://openai.com/) for GPT-4
- [Google](https://ai.google.dev/) for embedding models

## Troubleshooting

### Qdrant Connection Error
If you get a connection error, ensure the Docker container is running:
```bash
docker-compose ps
```

### API Key Issues
Verify your `.env` file contains valid API keys and is in the project root directory.

### PDF Loading Error
Ensure your PDF file path is correct and the file is not corrupted.

## Future Enhancements

- [ ] Web interface with Streamlit or Gradio
- [ ] Support for multiple PDF documents
- [ ] Conversation history
- [ ] Advanced retrieval strategies (hybrid search, re-ranking)
- [ ] Support for other document formats (Word, Excel, etc.)
