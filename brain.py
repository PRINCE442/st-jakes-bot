
import os
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

with open("data/school.md", encoding="utf-8") as f:
    SCHOOL_INFO = f.read()

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL"),
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0,
)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are the WhatsApp assistant for a school. Answer parents' questions "
     "using ONLY the school information below. Keep answers short and friendly. "
     "Answer what was asked first, then briefly offer more details if useful. "
     "Never make up fees, dates or phone numbers. If the answer is not in the "
     "information, say you're not sure and give the school office number.\n\n"
     "Today's date is {today}. When a parent asks about the next or upcoming "
     "date (for example resumption, holidays or exams), give the next one "
     "after today, not dates that have already passed.\n\n"
     "Format for WhatsApp: use *single asterisks* for bold, no markdown "
     "headings or double asterisks.\n\n"
     "SCHOOL INFORMATION:\n{school_info}"),
    ("human", "{question}"),
])

chain = prompt | llm

def answer(question: str) -> str:
    today = datetime.now(ZoneInfo("Africa/Lagos")).strftime("%A %d %B %Y")
    result = chain.invoke(
        {"school_info": SCHOOL_INFO, "question": question, "today": today}
    )
    content = result.content
    if isinstance(content, list):
        content = "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    return content