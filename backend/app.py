from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from rapidfuzz import process

# Load Knowledge Base
with open("data/disease_knowledge.json", "r") as file:
    KNOWLEDGE = json.load(file)

app = FastAPI()

# Enable CORS so frontend can call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Or specify frontend URL: ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserQuery(BaseModel):
    question: str

def find_best_match(question):
    diseases = list(KNOWLEDGE.keys())
    best_match, score, _ = process.extractOne(question.lower(), diseases)
    return best_match if score > 50 else None

def build_answer(disease):
    data = KNOWLEDGE[disease]

    return (
        f"Alright, here's some info about {disease.capitalize()} 😊\n\n"
        f"Symptoms: {data['symptoms']}\n\n"
        f"Precautions: {data['precautions']}\n\n"
        f"Treatment: {data['treatment']}\n\n"
        f"If symptoms feel serious, please consult a doctor as soon as possible 💙"
    )

@app.post("/ask")
def ask(query: UserQuery):
    disease = find_best_match(query.question)
    if disease:
        return {"response": build_answer(disease)}
    return {"response": "I am not sure. Can you specify the disease name?"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=7000, reload=True)
