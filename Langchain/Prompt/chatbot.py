from langchain_openai import ChatOpenAI,OpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
import os
load_dotenv()

model=ChatOpenAI()

chat_history=[
    SystemMessage(content="You are a helpful assistant')")
]

# infinite loop use while True
while True:
    user_input=input("you:")
    chat_history.append(HumanMessage(content=user_input))
    
    if user_input=="exit":
        print("\nConversation stored in file:\n")

    with open("chatbot_history.txt", "r", encoding="utf-8") as file:
        print(file.read()) 
        break
    
    result=model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI:", result.content)
    
    # save conversation in chat_history.txt
    with open("chatbot_history.txt", "a", encoding="utf-8") as file:
        file.write(f"You: {user_input}\n")
        file.write(f"AI: {result.content}\n")
print(chat_history) 

    