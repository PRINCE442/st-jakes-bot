
from fastapi import FastAPI, Form, Response
from twilio.twiml.messaging_response import MessagingResponse

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/whatsapp")
async def whatsapp(Body: str = Form(""), From: str = Form("")):
    print(f"Message from {From}: {Body}")
    reply = MessagingResponse()
    reply.message("Hi! I'm the Greenfield Academy assistant. Ask me about fees, dates or admissions.")
    return Response(content=str(reply), media_type="application/xml")