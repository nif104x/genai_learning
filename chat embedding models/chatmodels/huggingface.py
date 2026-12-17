from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1-0528"
)
model = ChatHuggingFace(llm=llm)

response = model.invoke("Who are U?")
print(response.content)