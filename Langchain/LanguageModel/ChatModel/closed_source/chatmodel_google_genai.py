from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()

# create object
model=ChatGoogleGenerativeAI(
    model='gemini-1.5-pro')

# communicate with model
result=model.invoke("capital of france")
print(result.content)
