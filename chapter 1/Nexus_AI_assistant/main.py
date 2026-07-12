tasks = []

while True:
    print("   ========== 🤖 NEXUS AI ASSISTANT ==========")
      
      
    print("========== Your Personal AI Task Manager ==========")

    print("                1.  ➕ Add Task")
    print("                2.  📋 View Tasks")
    print("                3.  ❌ Delete Task")
    print("                4.  ✏️ Update Task")
    print("                5.  🔍 Search Task")
    print("                6.  📊 Count Tasks")
    print("                7.  💾 Save Tasks")
    print("                8.  📂 Load Tasks")
    print("                9.  🚪 Exit")

    print("=" * 55)
    choice=input("Enter your Choice : ")
    if choice == "1":
    
         task = input("Enter tasks: ")
         tasks.append(task)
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
         delete_number = int(input("Enter tasks number to delete: "))
         if (delete_number >= 1 and delete_number <= len(tasks)):
            tasks.pop(delete_number-1)
            print("Task Deleted Successfully")
         else:
            print("Invalid Tasks") 

    elif choice == "4":
       if len(tasks)==0:
          print("No Tasks Available")
       else:
          update_number=int(input("Enter tasks number to be Updated: "))
          if (update_number >=1 and update_number <= len(tasks)):
             new_task= input("Enter New Task:")
             tasks[update_number - 1]=new_task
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
        if len(tasks)==0:
             print("No Tasks Available")
        
        else:
            
            file=open("tasks.txt" , "w")
            

            for task in tasks:

              file.write(task + " " + "\n")
            
            print("Tasks Saved Successfully")
            file.close()

    elif choice == "8":
       
            file=open("tasks.txt" , "r")
            
            data=file.read()
            tasks = data.split("\n")
            tasks.remove("")
            
            print("Tasks Loaded Successfully")
            file.close()

    elif choice == "9":
        print("Thank you for using Nexus AI Assistant")
        break
                     
