from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# create object
model=ChatOpenAI(
    model='gpt-4',temperature=0,max_completion_tokens=10)

# communicate with model
result=model.invoke("capital of france")
print(result.content)
