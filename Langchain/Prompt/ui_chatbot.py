from tkinter import *
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

model = ChatOpenAI()

chat_history = [
    SystemMessage(content="You are a helpful assistant.")
]

# ----------------- Function -----------------
def send_message():
    user_input = entry.get()

    if user_input == "exit":
        root.destroy()
        return

    chat_box.insert(END, f"You: {user_input}\n")

    chat_history.append(HumanMessage(content=user_input))

    result = model.invoke(chat_history)

    chat_history.append(AIMessage(content=result.content))

    chat_box.insert(END, f"AI: {result.content}\n\n")

    with open("chatbot_history.txt", "a", encoding="utf-8") as file:
        file.write(f"You: {user_input}\n")
        file.write(f"AI: {result.content}\n\n")

    entry.delete(0, END)


# ----------------- UI -----------------
root = Tk()
root.title("LangChain ChatBot")
root.geometry("700x500")

chat_box = Text(root, width=80, height=25)
chat_box.pack(pady=10)

entry = Entry(root, width=60)
entry.pack(side=LEFT, padx=10, pady=10)

send_btn = Button(root, text="Send", command=send_message)
send_btn.pack(side=LEFT)

root.mainloop()