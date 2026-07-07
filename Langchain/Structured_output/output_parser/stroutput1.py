from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatOpenAI()


# first propmt
template1=PromptTemplate(
    template="write a detail report on {topic}",
    input_variables=['topic']
)

# second prompt
template2=PromptTemplate(
    template="write a 5 lines on following text./n {text}",
    input_variables=['text']
)



# work on chain -->is a pipeline
parser=StrOutputParser()
chain=template1 | model | parser | template2 |model | parser
result=chain.invoke({'topic':'black hole'})
print(result)
