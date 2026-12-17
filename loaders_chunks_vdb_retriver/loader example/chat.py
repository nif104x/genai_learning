from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import TextLoader

load_dotenv()


print("Loading document...")
data = TextLoader("document_loaders/notes.txt")
docs = data.load()

template = ChatPromptTemplate.from_messages(
    [
        ("system", " Your are a AI that summarizes the text in 30 words"),
        ("human", "{data}")
    ]
)
print("Document loaded!")

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
)

print("Invoking model...")
fianl_prompt = template.format_messages(data=docs[0].page_content)

response = model.invoke(fianl_prompt)

print("Response received!")
print(response.content)
