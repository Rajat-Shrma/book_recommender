from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from book_recommender.pipeline.recommendation import Recommendation

app = FastAPI(title="Book Recommendation System")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

recommendation = Recommendation()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "books": None
        }
    )


@app.post("/", response_class=HTMLResponse)
async def recommend(request: Request, book: str = Form(...)):

    books = recommendation.recommend(book)

    print(books)              # Add this
    print(len(books))         # Add th

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "books": books
        }
    )   