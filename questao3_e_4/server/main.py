from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel

app = FastAPI()

id_counter = 4

class Student(BaseModel):
    name: str
    grade: float

students_df = pd.DataFrame(
    {
        "id": [1, 2, 3],
        "name": ["Lucas", "Carlos", "Fernanda"],
        "grade": [8.5, 7.2, 9.3],
    }
)

@app.post("/alunos")
async def add_student(student: Student):
    global id_counter
    new_student = {"id": id_counter, "name": student.name, "grade": student.grade}
    if students_df[students_df["name"] == student.name].empty:
        students_df.loc[len(students_df)] = new_student
        id_counter += 1
        return {"message": "Aluno adicionado com sucesso.", "student": new_student}
    else:
        return {"message": "Aluno já existe."}

@app.get("/alunos/{name}")
async def get_student(name: str):
    student = students_df[students_df["name"] == name]
    if not student.empty:
        student_grade = student.iloc[0]["grade"]
        return {"message": "Aluno encontrado.", "grade": student_grade}
    else:
        return {"message": "Aluno não registrado."}

#Questão 4 aqui
@app.get('/alunos')
async def get_all_students():
    return {"message": "Lista de alunos", "students": students_df.to_dict(orient='records')}