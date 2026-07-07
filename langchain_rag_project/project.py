from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableLambda,RunnableParallel

# indexing
load_dotenv()
video_id = "LPZh9BOjkQs"

try:
    ytt_api = YouTubeTranscriptApi()
    # if you dont care which lang this return the best one
    transcript_list = ytt_api.fetch(video_id, languages=["en"])
    
    # flatten it plain text
    transcript=" ".join(chunk.text for chunk in transcript_list)
    
except TranscriptsDisabled:
    print("no caption")

# 2.text splliting

splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
chunks=splitter.create_documents([transcript])

# 3. embedding generate and store in vector store

embedding=OpenAIEmbeddings(model="text-embedding-3-large")
vector_store=FAISS.from_documents(chunks,embedding)
# print(vector_store.index.ntotal)

# 4.retriver

retriver=vector_store.as_retriever(search_type="similarity",search_kwargs={"k":4})
# result=retriver.invoke("what is deepmind")

# 5.augumented

llm=ChatOpenAI()

prompt=PromptTemplate(
    template="""
    You are helpful assiatance.
    answer only from the provided transcript Context.
    if the context is insufficient just say you dont known
    {context}
    question: {question}
    
    """,
    input_variables=['context','question']
)

# question="is the topic of aliens discussed in this video ? if yes then what was discused"
# retrieve_docs=retriver.invoke(question) 
# need to join Content
# content_join="\n\n".join(doc.page_content for doc in retrieve_docs)
# final_prompt=prompt.invoke({"context":content_join,"question":question})
# 6. generation
# answer=llm.invoke(final_prompt)
# print(answer.content)

# Runnables
parser=StrOutputParser()
def format_doc(retrieve_docs):
    content_join="\n\n".join(doc.page_content for doc in retrieve_docs)
    return content_join

parallel_chain=RunnableParallel({
    "context":retriver|RunnableLambda(format_doc),
    "question":RunnablePassthrough()
})
    
main_chain=parallel_chain|prompt|llm|parser
results=main_chain.invoke("can you summarize the video")
print(results)    

