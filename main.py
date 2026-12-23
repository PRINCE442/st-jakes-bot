
from fastapi import FastAPI, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from brain import answer

app = FastAPI()

FALLBACK_REPLY = (
    "Sorry, I can't answer right now. "
    "Please call the school office on +234 800 000 0000."
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/whatsapp")
async def whatsapp(Body: str = Form(""), From: str = Form("")):
    print(f"Message from {From}: {Body}")
    try:
        text = answer(Body)
    except Exception as error:
        print(f"answer() failed: {error!r}")
        text = FALLBACK_REPLY
    reply = MessagingResponse()
    reply.message(text)
    return Response(content=str(reply), media_type="application/xml")