from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()

# create object
model=ChatAnthropic(
    model='claude-3-5-sonnet-20241022')

# communicate with model
result=model.invoke("what is capital of france")
print(result.content)
