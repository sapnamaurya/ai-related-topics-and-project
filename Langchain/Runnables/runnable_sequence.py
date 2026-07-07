from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()

# create a prompt()
prompt=PromptTemplate(
    template="write ajoke about {topic}",
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template="explain the following joke - {text}",
    input_variables=['text']
)
model=ChatOpenAI()

parser=StrOutputParser()

chain=RunnableSequence(prompt,model,parser,prompt2,model,parser)

print(chain.invoke({"topic":"joke"}))
