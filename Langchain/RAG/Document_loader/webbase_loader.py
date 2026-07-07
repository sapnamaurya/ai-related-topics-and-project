from langchain_community.document_loaders import WebBaseLoader

url="https://sarkariresult.com.cm/delhi-high-court-hjs-2026/"

loader=WebBaseLoader(url)

docs=loader.load()

print(len(docs))

print(docs[0].page_content)