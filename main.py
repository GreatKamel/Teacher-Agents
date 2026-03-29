import os
from typing import Optional

from fastapi import FastAPI, UploadFile, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import shutil
from dotenv import load_dotenv

from Backend.RAG_System.RAG_Funcs import ingest_document
from Backend.backend_main import create_response, format_langgraph_response, _escape

load_dotenv()
groq_key = os.getenv('GROQ_API_KEY')
app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/chat", response_class=HTMLResponse)
async def chat(
        request: Request,
        pdf_file: Optional[UploadFile] = None,
        prompt: str = Form(...),
):

    print('Here')
    try:

        if pdf_file is not None and pdf_file.filename:
            file_location = f"temp_{pdf_file.filename}"
            with open(file_location, "wb") as f:
                shutil.copyfileobj(pdf_file.file, f)
            ingest_document(file_location, 2)

        response = create_response(prompt, groq_key)
        print('graph done')
        response_html = format_langgraph_response(response)
        print('script done')

        # Nur das Bot-Nachrichten-Fragment zurückgeben
        return HTMLResponse(content=f"""
            <div class="msg-row">
                <div class="avatar bot">Q</div>
                <div class="bubble bot">
                    <div class="questions-wrapper">
                        {response_html}
                    </div>
                </div>
            </div>
        """)

    except Exception as e:
        # Fehler als sichtbares HTML-Fragment zurückgeben (kein stiller 500-Fehler)
        import traceback
        traceback.print_exc()
        error_msg = _escape(str(e))
        return HTMLResponse(
            status_code=200,  # 200 damit HTMX den Body anzeigt statt responseError
            content=f"""
            <div class="msg-row">
                <div class="avatar bot">Q</div>
                <div class="bubble bot" style="color: var(--wrong);">
                    ⚠ Fehler: {error_msg}
                </div>
            </div>
        """
        )