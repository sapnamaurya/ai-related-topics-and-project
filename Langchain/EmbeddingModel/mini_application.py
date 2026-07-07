# similarity found with user query and sytem query

from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()
embedding=OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=300)

documents = [
    "Virat Kohli is an Indian cricketer and one of the greatest batsmen in modern cricket.",
    "Jasprit Bumrah is an Indian fast bowler known for his unique bowling action and yorkers.",
    "Vijay Shankar is an Indian all-rounder who has represented India in international cricket.",
    "Rohit Sharma is the captain of the Indian cricket team in ODIs and a prolific opening batsman.",
    "MS Dhoni is a former Indian captain known for his calm leadership and finishing ability.",
    "Sachin Tendulkar is regarded as one of the greatest cricketers of all time and is known as the God of Cricket.",
    "Hardik Pandya is an Indian all-rounder known for his explosive batting and fast bowling.",
    "KL Rahul is an Indian wicketkeeper-batsman who has played across all formats.",
    "Shubman Gill is a young Indian opening batsman known for his elegant stroke play.",
    "Ravindra Jadeja is one of the best all-rounders in world cricket with excellent fielding skills."
]
user_query="tell me about virat kohli"
# doc embedding and user query embedding
doc_embed=embedding.embed_documents(documents)
user_embed=embedding.embed_query(user_query)
# find the similarity score between user query and documents
score=cosine_similarity([user_embed],doc_embed)[0]
print("score:", score)

index,score=sorted(list(enumerate(score)), key=lambda x: x[1])[-1]
print("index,score", index,score)

print(user_query)
print(documents[index])
print("similarity score:", score)



# result=embedding.embed_documents(documents)