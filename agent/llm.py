from langchain_openai import ChatOpenAI

from settings import settings

llm = ChatOpenAI(
    model="gpt-5.5",
    api_key=settings.OPENAI_API_KEY,
    temperature=0,
)
