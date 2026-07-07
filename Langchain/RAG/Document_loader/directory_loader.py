from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader=DirectoryLoader(
    path='books',
    # all pdf file then use
    glob='*.pdf',
    loader_cls=PyPDFLoader
)
# use 2, 3 pdf
docs=loader.load()
# use multiple pdfs more benificalls class type generator

doc=loader.lazy_load()
for i in doc:
    print(i.metadata)