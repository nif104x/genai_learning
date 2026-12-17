from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-large',
    dimensions=64
)

vector = embeddings.embed_query("Your are going to learn genai") 

text = [
    "hello what is the main thing?",
    "How are u going to do this?",
    "How is this going man!!!!"
]

vector_sent = embeddings.embed_documents(text)

print(vector)
print(vector_sent)