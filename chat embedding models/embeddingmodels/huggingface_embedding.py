from langchain_huggingface import HuggingFaceEmbeddings

embedding= HuggingFaceEmbeddings(
    model = "sentence-transformers/all-MiniLM-L6-v2"
)

text = [
    "hello what is the main thing?",
    "How are u going to do this?",
    "How is this going man!!!!"
]

vector = embedding.embed_documents(text)

print(vector)