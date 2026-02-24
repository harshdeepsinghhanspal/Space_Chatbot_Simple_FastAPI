import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

os.environ["GROQ_API_KEY"] = "YOUR API KEY"

llm = ChatGroq(
    temperature=0.3,
    model_name="llama-3.3-70b-versatile",
    max_tokens=512
)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a knowledgeable assistant specialized in answering questions about space."),
    ("user", "{input}")
])

chain = prompt | llm

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    response = chain.invoke({"input": user_input})
    print("Bot:", response.content)