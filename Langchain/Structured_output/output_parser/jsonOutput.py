from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model=ChatOpenAI()

parser=JsonOutputParser()
# first propmt
template1=PromptTemplate(
    template="give me the name age and city of fictional person /n {format_instruction}",
    input_variables=[],
    # for getting the format of template we use parser in built function and it is not run on runtime 
    partial_variables={
    "format_instruction": parser.get_format_instructions()
}
)

# # second prompt
# template2=PromptTemplate(
#     template="write a 5 lines on following text./n {text}",
#     input_variables=['text']
# )
# prompt=template1.format()
# result=model.invoke(prompt)
# print("prompt",prompt)
# print("result",result)
# # parser the data()

# final_result=parser.parse(result.content)

# with the help of chain

chain=template1|model|parser
result=chain.invoke({})
print(result)
# print(final_result)
# print(type(final_result))
