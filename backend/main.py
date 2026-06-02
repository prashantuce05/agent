from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.request_models import UserPrompt
from workflows.financial_workflow import run_financial_workflow

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.request_models import UserPrompt
from workflows.financial_workflow import run_financial_workflow

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health():
    return {
        "status": "UP"
    }


@app.post("/optimize")
def optimize(request: UserPrompt):

    result = run_financial_workflow(request.prompt)

    return {
        "status": "SUCCESS",
        "result": result
    }