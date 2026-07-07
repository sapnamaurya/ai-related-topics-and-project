from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence,RunnableBranch,RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

# create a prompt()
prompt=PromptTemplate(
    template="write a detail report on  {topic}",
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template="summarize the following text  on{text}",
    input_variables=['text']
)
model=ChatOpenAI()

parser=StrOutputParser()

seq_chain=RunnableSequence(prompt,model,parser)

branch_chain=RunnableBranch(
#    if conditions () and default is else condition
   
    (lambda x: len(x.split())>100,RunnableSequence(prompt2,model,parser)),
    RunnablePassthrough()
    
)
# parallel_chain=RunnableParallel(
#     {
#        "tweet": RunnableSequence(prompt,model,parser),
#        "linkedin": RunnableSequence(prompt2,model,parser)
#     })

final_chain=RunnableSequence(seq_chain,branch_chain)
result=final_chain.invoke({"topic":"AI"})
print(result)





