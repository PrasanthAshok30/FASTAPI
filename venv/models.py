from sqlalchemy import Column, Intger , String , Boolean 
from database import Base;

class Todo(Base):
    __tablename__="todos"
    id = Column(Intger,primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    completed = Column(Boolean, default=False)
    
    
    