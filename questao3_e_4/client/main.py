import httpx

BASE_URL = "http://127.0.0.1:8000"

def add_student(name: str, grade: float):
    response = httpx.post(f"{BASE_URL}/alunos", json={"name": name, "grade": grade})
    return response.json()

def get_student(name: str):
    response = httpx.get(f"{BASE_URL}/alunos/{name}")
    return response.json()

#Questão 4 aqui
def get_all_students():
    response = httpx.get(f"{BASE_URL}/alunos")
    return response.json()

print(add_student("joao Silva", 5.6))
print(get_student("joao Silva"))
print(get_all_students())