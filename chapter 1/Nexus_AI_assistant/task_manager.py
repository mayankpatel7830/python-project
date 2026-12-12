import json

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load_tasks(self):
        try:
            with open(self.filename,"r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save_tasks(self,tasks):
        with open(self.filename,"w") as file:
            json.dump(tasks,file,indent=4)  