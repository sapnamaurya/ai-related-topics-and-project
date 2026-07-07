from langchain_text_splitters import RecursiveCharacterTextSplitter,Language



text="""num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
else:
    print("Not Prime")"""
    
splitter=RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=100,
    chunk_overlap=0
)    

chunks=splitter.split_text(text)

print(chunks[0])