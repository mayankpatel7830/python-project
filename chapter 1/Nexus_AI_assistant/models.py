from pydantic import BaseModel  #This is Blueprint to send new task

class TaskCreate(BaseModel):
    title: str                  #This is Order Slip of what user send  to us

class TaskResponse(BaseModel):  #This is the receipt what we send back to user 
    id        : int
    title     : str
    completed : bool

