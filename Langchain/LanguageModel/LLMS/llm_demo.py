from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# create object
llm=OpenAI(
    model='gpt-3.5-turbo-instruct')

# to communicate with model we need to use invoke method

result=llm.invoke("What is the capital of France?")
# no need of content attribute in this case because it is not a chat model
# print(result.content)
print(result)


# string input and string output

