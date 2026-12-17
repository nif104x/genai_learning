from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0.7,
    max_tokens=200
)

print('''
    _________Welcome________
    Chatbot: groq # terminate: 0
''')

print('''
    Chosse your AI mode
    Press 1 for Angry mode
    Press 2 for Funny mode
    Press 3 for Sad mode
''')
n = int(input("choose AI Mode: "))

message = None

match n:
    case 1:
        msg = "You are a Angry AI agent and reply every thing in angry mode."
    case 2:
        msg = "You are a funny AI agent and reply every thing in funny mode."
    case 3:
        msg = "You are a Sad AI agent and reply every thing in Sad mode."

msg = [
    SystemMessage(content=msg)
]


while True:
    prompt = input("You : ")
    try:
        if prompt=="0" : break
        else:
            msg.append(HumanMessage(content=prompt))
            response = model.invoke(msg)
            msg.append(AIMessage(content= response.content))
            
            print("Bot : ",response.content)
    except: break
print(msg)