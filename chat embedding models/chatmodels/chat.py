from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

# model = init_chat_model("openai:gpt-5")  # need money
# if use model class
# from langchain_openai import ChatOpenAI
# model = ChatOpenAI(model = "gpt-5")

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0.7,
    max_tokens=200
)

# model = init_chat_model("google_genai:gemini-4-hydrogen")

# if use model class instead of initchatmodel:

# from langchain_mistralai import ChatMistralAI
# model = ChatMistralAI(model= "mistral-small-latest", temperature=0.5, max_tokens=20)  # need money

# print(model)
response = model.invoke("Give me a paragraph on machine learning")
print(response.content)