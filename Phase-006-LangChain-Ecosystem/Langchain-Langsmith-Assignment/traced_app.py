from dotenv import load_dotenv

load_dotenv(override=True)

from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

question = input("Enter your question: ")

response = model.invoke(question)

print("\nGemini Response:\n")
print(response.text)