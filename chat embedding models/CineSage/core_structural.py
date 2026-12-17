from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from typing import List, Optional
from pydantic import BaseModel
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = init_chat_model(
    "groq:openai/gpt-oss-120b"
)


class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: Optional[List[str]] = None
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[str] = None
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    ("system", """
Extract movie information from the paragraph.

Rules:
- Cast must contain actor names only.
- Do not invent information.
- Use null for missing optional fields.
- {format_instructions}
    """),
    ("human", "{paragraph}")
])

para = input("Give your Paragraph: ")

final_Prompt = prompt.invoke({
    "paragraph": para,
    "format_instructions": parser.get_format_instructions()
})

response = model.invoke(final_Prompt)
movie_data = parser.parse(response.content)

print(movie_data.title)
print(movie_data.release_year)
print(movie_data.genre)
print(movie_data.director)
print(movie_data.cast)
print(movie_data.rating)
print(movie_data.summary)

print(movie_data.model_dump_json(indent=4))