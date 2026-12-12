import json
from datetime import datetime                     #Record when archive created 
def load_archives():                              #Reads previous archive history
    try:
        with open("archive.json","r") as file:    #Open the file for Reading
            archives = json.load(file)            #Converts JSON into Python
                                                  #json.load = file -->Python     
        return archives
    
    except FileNotFoundError:

        return []



def save_archives(archives):                      #Save the updated archive history
    with open("archive.json" , "w") as file:
        json.dump(archives,file,indent = 4)       #json.dump = Python -->File


def load_task_history():
    try:
        with open("task_history.json", "r") as file:
            history = json.load(file)
        return history
    except FileNotFoundError:
        return []



def save_task_history(history):
    with open("task_history.json", "w") as file:
        json.dump(history, file, indent=4)

        
tasks = []

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            data = file.read()

        tasks = []
        for line in data.split("\n"):
            if line.strip():
                tasks.append(line.strip())

        return tasks

    except FileNotFoundError:


        
        return []

def save_tasks():
    file = open("tasks.txt","w")
    for task in tasks:
        file.write(task + "\n")
    file.close()


def replace_tasks():
    if len(tasks) == 0:
        print("No tasks available to archive")
        return
    archives = load_archives()
    old_tasks = tasks.copy()                      #old_tasks keep seprate copy of list

    archive_record = {
        "archive_id" : len(archives) + 1,
        "date" : 
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "tasks": old_tasks
    }
    archives.append(archive_record) 
    save_archives(archives)                       #Archive saved permanetly
    tasks.clear()
    save_tasks()


            

tasks = load_tasks()


while True:
        print("   ========== 🤖 NEXUS AI ASSISTANT ==========")
        print("========== Your Personal AI Task Manager =========" \
    "=")

        print("                1.  ➕ Add Task")
        print("                2.  📋 View Tasks")
        print("                3.  ❌ Delete Task")
        print("                4.  ✏️ Update Task")
        print("                5.  🔍 Search Task")
        print("                6.  📊 Count Tasks")
        print("                7.  💾 Save Tasks")
        print("                8.  📂 Load Tasks")
        print("                9.  📦 Replace Tasks")
        print("               10.  🚪 Exit")

        print("=" * 55)
        choice=input("Enter your Choice : ")
        if choice == "1":
    
             task = input("Enter tasks: ")  #task store here
             tasks.append(task)             #for adding New Tasks
             save_tasks()                   #updated task list write in tasks.txt



             print("Task added Successfully")
    
        elif choice == "2":



            if len(tasks)==0:
               print("No Tasks Available")
            else:
               for index, task in enumerate(tasks,start=1):
                   print(index, task)

        elif choice == "3":
            if len(tasks)==0:
               print("No Tasks Available")
            else:
            
             try:
                 delete_number = int(input("Enter task number:"))
             except ValueError:
                 print("Please enter a valid number.")
                 continue
             if (delete_number >= 1 and delete_number <= len(tasks)):

                #Capture the old Tasks
                old_task = tasks[delete_number - 1] #bcs pop remove task so to capture value and save history
                
                #Load Existing History
                history = load_task_history() #Load all previous tasks history from JSON
                
                #Create Deletion Record
                history_record = {
                    "action": "deleted",
                    "date":
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "task_number": delete_number,
                    "old_task": old_task,
                    "new_task": None
                    }


                #Add and Save the records
                history.append(history_record) #append add new record without removing old
                save_task_history(history) #write complete update history to task_history.json
                
                #Remove the Task from Active Tasks
                tasks.pop(delete_number-1)
                save_tasks()
                print("Task Deleted Successfully")
             else:
                    
                    print("Invalid Tasks") 

        elif choice == "4":
           if len(tasks)==0:
              print("No Tasks Available")  
           else:
              
              update_number=int(input("Enter tasks number to be Updated: "))
              if (update_number >=1 and update_number <= len(tasks)):
                 old_task = tasks[update_number - 1]  #help me from losing old tasks
                 new_task= input("Enter New Task:")
                 history =  load_task_history()
                 history_record = {
                     "action": "updated",
                     "date":
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "task_number": update_number,
                    "old_task": old_task,
                    "new_task": new_task
                 }

                 history.append(history_record)
                 save_task_history(history)

                 tasks[update_number - 1]=new_task
                 save_tasks()
                 print("Tasks Updated Successfully")


              else:
                 print("Invalid Tasks")

        elif choice == "5":
           if len(tasks)==0:
              print("No Tasks Available")
           else:
              search_name=input("Enter Task name to be Searched:").lower()
              for task in tasks:
                  if search_name == task.lower():
                     print("Task Found")
                     break
              else:
                  print("Tasks Not Found")

            
             

        elif choice == "6":
           if len(tasks)==0:
                 print("No Tasks Available")
           else:      
                 print("Total Tasks:",len(tasks))

        elif choice == "7":
            save_tasks()
            print("Tasks Saved Successfully")
                

        elif choice == "8":
            tasks = load_tasks()

            print("Tasks Loaded Successfully")

        elif choice == "9":
            replace_tasks()

            print("Tasks Archived and Replaced Successfully")

        elif choice == "10":
            print("Thank you for using Nexus AI Assistant")
            break
                     
