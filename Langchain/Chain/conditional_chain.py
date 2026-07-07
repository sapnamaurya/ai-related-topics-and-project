from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnableParallel

load_dotenv()

model=ChatOpenAI()

prompt1=PromptTemplate(
    template="classify the sentimental of the followng feedback text is positive or nega"
)