"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
   "Clube de Xadrez": {
      "description": "Aprenda estratégias e participe de torneios de xadrez",
      "schedule": "Sextas, 15h30 - 17h",
      "max_participants": 12,
      "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
   },
   "Aula de Programação": {
      "description": "Aprenda fundamentos de programação e desenvolva projetos de software",
      "schedule": "Terças e quintas, 15h30 - 16h30",
      "max_participants": 20,
      "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
   },
   "Educação Física": {
      "description": "Educação física e atividades esportivas",
      "schedule": "Segundas, quartas e sextas, 14h - 15h",
      "max_participants": 30,
      "participants": ["john@mergington.edu", "olivia@mergington.edu"]
   },
   "Basquete": {
      "description": "Treino e competição de basquete",
      "schedule": "Terças e quintas, 16h30 - 18h",
      "max_participants": 15,
      "participants": ["lucas@mergington.edu"]
   },
   "Futsal": {
      "description": "Prática e torneios de futsal",
      "schedule": "Segundas e quartas, 15h - 16h30",
      "max_participants": 18,
      "participants": ["carlos@mergington.edu", "diego@mergington.edu"]
   },
   "Clube de Artes": {
      "description": "Pintura, desenho e exploração de diferentes técnicas artísticas",
      "schedule": "Quartas, 15h30 - 17h",
      "max_participants": 16,
      "participants": ["ana@mergington.edu"]
   },
   "Clube de Música": {
      "description": "Aprenda instrumentos e participe de apresentações musicais",
      "schedule": "Segundas e sextas, 16h - 17h30",
      "max_participants": 20,
      "participants": ["clara@mergington.edu", "rafael@mergington.edu"]
   },
   "Clube de Debate": {
      "description": "Desenvolva habilidades de oratória e participação em debates",
      "schedule": "Terças, 15h30 - 16h30",
      "max_participants": 14,
      "participants": ["julia@mergington.edu"]
   },
   "Clube de Ciências": {
      "description": "Experimentos práticos e exploração de conceitos científicos",
      "schedule": "Quintas, 16h - 17h30",
      "max_participants": 18,
      "participants": ["gabriel@mergington.edu", "isabella@mergington.edu"]
   }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")
    
    # Validar se o estudante já está inscrito
    if email in activities[activity_name]["participants"]:
      raise HTTPException(status_code=400, detail="Estudante já inscrito nessa atividade")

    # Get the specificy activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} inscrito(a) em {activity_name} com sucesso"}
