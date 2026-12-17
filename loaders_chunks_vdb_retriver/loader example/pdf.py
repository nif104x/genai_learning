from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("document_loaders/GRU.pdf")
docs = data.load()

# print(len(docs)) # total page... 15 docs
# print(docs)
print(docs[0].page_content)