def validate_task_name(task_name: str) -> bool:
    clean_name = task_name.strip()

    if not clean_name:
        return False

    return True

def validate_employee_name(employee_name: str) -> bool:
    clean_name = employee_name.strip()

    if not clean_name:
        return False

    return True

def validate_id(task_id: str) -> bool:
    return task_id.isdigit()

def validate_task(task_name:str,employee_name:str) -> bool:
    if not validate_task_name(task_name):
        return False
    if not validate_employee_name(employee_name):
        return False

    return True

def add_task(tasks:list,task_name:str,employee_name:str) -> bool:
    if not validate_task(task_name,employee_name):
        return False
    if not tasks:
        new_id = 1
    else:
        new_id = max([task["id"] for task in tasks])+1

    new_task = {
        "id": new_id,
        "name": task_name.strip(),
        "employee": employee_name.strip(),
        "completed": False
    }
    tasks.append(new_task)

    return True

def show_all_tasks(tasks:list) -> None:
    if not tasks:
        print("No tasks found")
        return

    for task in tasks:
        print("----------------------------------")
        print(f"Task ID: {task['id']}")
        print(f"Task name: {task['name']}")
        print(f"Task employee: {task['employee']}")

        if task['completed']:
            print("Status: Completed")
        else:
            print("Status: Open")
    print("----------------------------------")

def find_task(tasks:list,task_id:int) -> dict|None:
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def complete_task(tasks:list,task_id:int) -> bool:
    task = find_task(tasks,task_id)
    if task is None:
        return False
    task["completed"] = True
    return True

def delete_task(tasks:list,task_id:int) -> bool:
    task = find_task(tasks,task_id)
    if task is None:
        return False
    tasks.remove(task)
    return True

def update_task(tasks:list,task_id:int,task_name:str,employee_name:str) -> bool:
    task = find_task(tasks,task_id)
    if task is None:
        return False

    if not validate_task(task_name,employee_name):
        return False

    task["employee"] = employee_name.strip()
    task["name"] = task_name.strip()
    return True

def print_menu():
    print("====Task list====")
    print("1. Add task")
    print("2. Update task")
    print("3. Delete task")
    print("4. Show all tasks")
    print("5. Complete task")
    print("Q. Exit")

def main():
    tasks = [
        {
            "id": 1,
            "name": "Call customer",
            "employee": "Daniel",
            "completed": False
        },
        {
            "id": 2,
            "name": "Prepare report",
            "employee": "Noam",
            "completed": True
        },
        {
            "id": 3,
            "name": "Send invoice",
            "employee": "Daniel",
            "completed": False
        }
    ]
    while True:
        print_menu()
        choice = input("Choose: ").strip().lower()


        if choice == "1":
            task_name = input("Enter task name: ")
            if not validate_task_name(task_name):
                print("Invalid task name")
                continue

            employee_name = input("Enter employee name: ")
            if not validate_employee_name(employee_name):
                print("Invalid employee name")
                continue

            if add_task(tasks,task_name,employee_name):
                print("Task added")
            else:
                print("Could not add task")


        elif choice == "2":
            task_id = input("Enter task ID: ")
            if not validate_id(task_id):
                print("Invalid task ID")
                continue

            task_id = int(task_id)
            if find_task(tasks,task_id) is None:
                print("Task not found")
                continue

            task_name = input("Enter task name: ")
            if not validate_task_name(task_name):
                print("Invalid task name")
                continue

            employee_name = input("Enter employee name: ")
            if not validate_employee_name(employee_name):
                print("Invalid employee name")
                continue

            if update_task(tasks,task_id,task_name,employee_name):
                print("Task updated")
            else:
                print("could not update task")


        elif choice == "3":
            task_id = input("Enter task ID: ")
            if not validate_id(task_id):
                print("Invalid task ID")
                continue

            if delete_task(tasks,int(task_id)):
                print("Task deleted")
            else:
                print("Task not found")


        elif choice == "4":
            show_all_tasks(tasks)


        elif choice == "5":
            task_id = input("Enter task ID: ")
            if not validate_id(task_id):
                print("Invalid task ID")
                continue

            if complete_task(tasks,int(task_id)):
                print("Task completed!")
            else:
                print("Task not found")


        elif choice == "q":
            print("Bye!")
            break

        else:
            print("Invalid choice")



if __name__ == "__main__":
    main()