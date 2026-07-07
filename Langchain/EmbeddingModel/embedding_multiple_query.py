from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
embedding=OpenAIEmbeddings(
    model="text-embedding-3-large", 
    dimensions=32)

# result=embedding.embed_query("What is the capital of Germany?")
# for multiple
documents = ["What is the capital of Germany?", 
             "What is the capital of France?"]

result=embedding.embed_documents(documents)
print(str(result))