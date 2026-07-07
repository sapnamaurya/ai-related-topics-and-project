from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatOpenAI()

prompt1=PromptTemplate(
    template="generate a detailed report about the {topic}",
    input_variables=['topic']
)

summ_prompt=PromptTemplate(
    template="generate 5 points summary from the following text \n {text}",
    input_variables=['text']
)
parser=StrOutputParser()

chain=prompt1|model|parser|summ_prompt|model|parser

result=chain.invoke({'topic':'education'})

print(result)
chain.get_graph().print_ascii()