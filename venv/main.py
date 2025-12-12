from fastapi import FastAPI, Depends
from schemas import Todo as TodoSchema, TodoCreate
from sqlalchemy.orm import SessionLocal
from databse import Session
from models import Todo

app = FastAPI()

#Depedency for DB Session

def get_db():
    db = SessionLocal()
    try:
        yield db
        
    finally:
        db.close()

#POST - create TODO
@app.post("/todos", response_model= TodoSchema)
def create(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh()
    return db_todo

