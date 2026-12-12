from fastapi import FastAPI, HTTPException
from models import TaskCreate,TaskResponse
from task_manager import TaskManager

app = FastAPI()

#Initialize our manager . It will look for tasks.json
manager = TaskManager()

@app.get("/tasks" , response_model=list[TaskResponse]) #[@aap.get("/tasks")=>open waiter when made a order,response_model:list[TaskResponse]=>make sure data i send back is the list that follow our Reciept format]
def get_tasks():                                       #runs this functions 
    return manager.load_tasks()                        #give them list of tasks

@app.post("/tasks",response_model=TaskResponse)        #Waiter=>@app.post takes order to kitchen slip(task: TaskCreate)
def create_task(task: TaskCreate):
    tasks = manager.load_tasks()

    #Calculate the next ID automatically based on existing tasks
    next_id = len(tasks) + 1                           #this is next order no. recieved like there are already 3 orders it will tak 4

    new_task = {
        "id": next_id,                                 #This tasks 1
        "title": task.title,                           #This execute whatever i type in box
        "completed": False                             #Bcs new task isnt done yet
    }

    tasks.append(new_task)
    manager.save_tasks(tasks)                          #Save to the JSON file

    return new_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks = manager.load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            manager.save_tasks(tasks)
            return {"message": f"Task with ID {task_id} deleted successfully"}

        raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")