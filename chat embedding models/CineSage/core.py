from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()

model = init_chat_model(
    "groq:openai/gpt-oss-120b"
)


from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an expert movie information extraction assistant.

Your task is to analyze the provided paragraph and extract all relevant movie information.

Instructions:
- Identify all movie-related information available in the paragraph.
- Extract factual details accurately.
- If multiple movies are mentioned, extract information for each separately.
- Provide a short summary of each movie.
- Use "Not specified" for missing information.

Rules:
- No explanations, introductions, or additional commentary.
- Return only the requested output.
- Do not assume, guess, or fabricate information.
- Do not use external knowledge; rely only on the provided paragraph.
- Keep the summary concise (3-5 sentences).
- Under Cast, list actor names only, without character names.
- Follow the exact output format.

Output Format:

Movie Information:

Title:
Release Year:
Genre:
Director:
Cast: Actor Name, Actor Name, ...
Production Company:
Country:
Language:
Duration:
Key Themes:

Short Summary:
"""),

    ("human", """
Extract the information from the paragraph:
{paragraph}
""")
])

para = input("Give Your paragraph: ")

final_prompt = prompt.invoke(
    {"paragraph": para}
)

response = model.invoke(final_prompt)
print(response.content)


#####
"""
But this is not optimal for application building we need structural template like json,
show in core_structrul.py
"""