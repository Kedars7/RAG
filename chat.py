from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001"
)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)
# Take user input
user_query = input("Enter your question:")

# Get relevant chunks from vector store
search_results = vector_db.similarity_search(
    query = user_query
)

context = """\n\n\n""".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile location: {result.metadata['source']}" for result in search_results])

SYSYTEM_PROMPT = f"""You are an AI assistant who answers user queries based on the available context retrieved from the document along with page_contents and page number.

You should only answer the user based on the following context and navigate the user to open the right page number to know more.

Context: {context}
"""

response = openai_client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": SYSYTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]
)

print(f"🤖: {response.choices[0].message.content}")