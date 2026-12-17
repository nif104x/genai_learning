"""
This text splitter is the recommended one for generic text. It is parameterized by a list of characters. It tries to split on them in order until the chunks are small enough. The default list is ["\n\n", "\n", " ", ""]. This has the effect of trying to keep all paragraphs (and then sentences, and then words) together as long as possible, as those would generically seem to be the strongest semantically related pieces of text.
"""


from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 10,
    chunk_overlap = 1
)

data = TextLoader("document_loaders/notes.txt")
docs = data.load()


chunks = text_splitter.split_documents(docs)

# print(len(chunks))
for i in chunks:
    print(i.page_content)
    print("\n")