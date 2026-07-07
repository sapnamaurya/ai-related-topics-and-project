from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional
from pydantic import EmailStr,Field,BaseModel
load_dotenv()

model=ChatOpenAI()

# schema for structured 
class review(BaseModel):
    keythemes: list[str] = Field(description="write down all the key themes discussed in the review")
    summary: str = Field(description="summary of the review")
    sentiment: str = Field(description="sentiment of the review (positive, negative, neutral)")
    pros: Optional[list[str]] = Field(default=None, description="write down all the pros inisde the lists")
    cons:Annotated[Optional[list[str]],"write down all the cons inisde the lists"]
    

structure_output=model.with_structured_output(review)

result=structure_output.invoke("""recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

    "pros": [
        "Snapdragon 8 Gen 3 processor delivers lightning-fast performance",
        "Excellent gaming and multitasking",
        "5000mAh battery lasts all day",
        "45W fast charging",
        "S-Pen support",
        "200MP camera with excellent night mode",
        "Great zoom performance up to 30x",
        "Premium overall experience"
    ],

    "cons": [
        "Heavy and bulky for one-handed use",
        "Zoom quality decreases beyond 30x",
        "One UI includes unnecessary bloatware",
        "Expensive ($1,300)"
    ]
""")
print(result)
print(result.summary)
print(result.sentiment)
print(result.keythemes)
print(result.pros)
print(result.cons)