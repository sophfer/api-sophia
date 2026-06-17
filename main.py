from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "matricula": "2024118ISINF0062",
        "nome": "SOPHIA FERNANDA DA SILVA"
    }