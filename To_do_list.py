import json

file_name = "todo_list.json"

def load_task():
    try:
        with open (file_name, "r") as file:
            return json.load(file)
    except:
        return {"tasks":[]}

def save_task(tasks):
    try:
        with open (file_name, "w") as file:
            json.dump(tasks,file)
    except:
        print("Failed to Save.")

def view_tasks(tasks):
    print()
    task_list = tasks["tasks"]
    if len(task_list) == 0:
        print("No task to display")
    else:
        print("Your To-Do-List: ")
        
        for idx, task in enumerate(task_list):
            status = "[Completed]" if task["complete"] else "[Pending]"
            print(f"{idx + 1}. {task['description']} | {status}")

def create_task(tasks):
    description = input("Enter the task description: ").strip()
    
    if description:
        tasks["tasks"].append({"description": description, "complete": False})
        save_task(tasks)
        print("Task Added.")
    else:
        print("Description cannot be Empty.")

def mark_task_complete(tasks):
    view_tasks(tasks)
    try:
        tasks_number = int(input("Enter the task number to mark as complete: ").strip())
        if 1 <= tasks_number <= len(tasks):
            tasks["tasks"][tasks_number - 1]["complete"] = True
            save_task(tasks)
            print("Task marked as Complete.")
    except:
        print("Invaid number.")

def main():
    tasks = load_task()
    
    while True:
        print("\nTO-DO-LIST MANAGER")
        print()
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Exit")
        
        choice = int(input("Enter your choice: ").strip())
        
        if choice == 1:
            view_tasks(tasks)
        elif choice == 2:
            create_task(tasks)
        elif choice == 3:
            mark_task_complete(tasks)
        elif choice == 4:
            print("Godbye!")
            break
        else:
            print("Invalid Choice . Please try again.")
            
main()