from langchain_text_splitters import RecursiveCharacterTextSplitter




text="""Greetings from POD.Ai!

We are pleased to inform you that you are shortlisted for the next phase of hiring. We will conduct a round of personal interviews for the Inside Sales Strategist profile on July 7th, 2026 (Tuesday), which will include an assessment (20 mins), followed by a group discussion (GD), and then personal interviews.

The Interview is on company premises. Please find the Venue and reporting time details below.

Circle: Gurugram
Interview date: Tuesday, 7th July, 2026
Drive location: Josh Technology Group: Plot No. 861, Udyog Vihar, Phase 5, Gurugram, Haryana.
Google Maps: https://maps.app.goo.gl/ckhPsipgZhKCELwu6?g_st=aw
Reporting Time: 09:30 AM
Process Start Time: 10:00 AM
Contact Person: Simrandeep

Please fill out the Google Form and confirm your availability for the scheduled interview at the earliest. 

Guidelines to be followed:
A. Carry your laptop.
B. Dress code - Formals

Form Link: https://forms.gle/xVGfeEuJqmnU67cx7

We’re excited to meet you and explore the possibility of having you on board with POD.Ai!batana esse explain krna"""

splitter=RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=0,
)

chunks=splitter.split_text(text)

print(chunks)