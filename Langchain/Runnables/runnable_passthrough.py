from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough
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

joke_gen_chain=RunnableSequence(prompt,model,parser
                                )
parallel_chain=RunnableParallel({
"joke":RunnablePassthrough(),
"Explanation":RunnableSequence(prompt2,model,parser)
    
})

final_chain=RunnableSequence(joke_gen_chain,parallel_chain)
result=final_chain.invoke({"topic":"AI"})

print(result)
# print(chain.invoke({"topic":"joke"}))

