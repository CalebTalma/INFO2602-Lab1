from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
async def hello_world():
    return 'Hello, World!'

@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref: # select only the students with a given meal preference
              filtered_students.append(student) # add match student to the result
        return filtered_students
    return data

@app.get('/students/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student
    

@app.get('/stats')
async def get_stats():
    meal_counts = {}
    programme_counts = {}

    for student in data:
        meal = student['pref']
        programme = student['programme']

        if meal in meal_counts:
            meal_counts[meal] += 1
        else:
            meal_counts[meal] = 1

        if programme in programme_counts:
            programme_counts[programme] += 1
        else:
            programme_counts[programme] = 1

    return {
        "meals": meal_counts,
        "programmes": programme_counts
    }

@app.get('/add/{a}/{b}')
async def add(a: float, b: float):
   return {"result": a + b}

@app.get('/subtract/{a}/{b}')
async def subtract(a: float, b: float):
   return {"result": a - b}

@app.get('/multiply/{a}/{b}')
async def multiply(a: float, b: float):
   return {"result": a * b}

@app.get('/divide/{a}/{b}')
async def divide(a: float, b: float):
   if b == 0:
      return {"error": "Division by zero is not allowed"}
   return {"result": a / b}