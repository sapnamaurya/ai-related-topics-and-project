# chatbot
 in which one mistake means one thing is misiing if we print full chat history then they give in form of list 
 1. but which which send which person send message is not clear so we use langchain in built function to print chat history in proper format and one more thing is that 
 2. if we want to store chat history in file then we can do that also and if we want to read that file then we can do that also.

chat_history=[]

# infinite loop use while True
while True:
    user_input=input("you:")
    chat_history.append(user_input)
    
    if user_input=="exit":
        break
    result=model.invoke(chat_history)
    print("AI:", result.content)
print(chat_history)  


# for making a ui in python we use tkinter is a inbuilt function of python so we can use that to make a ui for our chatbot.

-----------------------------------------
|          LangChain Chatbot            |
-----------------------------------------
| You: Hi                              |
| AI: Hello                            |
|                                       |
| You: What is AI?                     |
| AI: Artificial Intelligence...       |
-----------------------------------------
| ___________________________ | Send |
-----------------------------------------
from tkinter import *

# create a window
root = Tk()

# WWINDOW TITLE
root.title("LangChain Chatbot")

# WINDOW SIZE
root.geometry("700x500")

# CREATE A CHAT AREA
chat_box = Text(root)

# SHOW TEXT BOX
chat_box.pack()
pack() places the widget inside the window.

Without .pack(), nothing appears.

# CREATE INPUT BOX
entry = Entry(root)

# SHOW ENTRY BOX
entry.pack()

# CREATE BUTTON
button = Button(root, text="Send")

# SHOW BUTTON
button.pack()

# START APPLICATION
root.mainloop()