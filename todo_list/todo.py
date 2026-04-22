tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks available")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks):
            print(i + 1, "-", task)

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!")

def delete_task():
    show_tasks()
    num = int(input("Enter task number to delete: "))
    if num <= len(tasks):
        tasks.pop(num - 1)
        print("Task deleted!")
    else:
        print("Invalid number")

def update_task():
    show_tasks()
    num = int(input("Enter task number to update: "))
    if num <= len(tasks):
        new_task = input("Enter new task: ")
        tasks[num - 1] = new_task
        print("Task updated!")
    else:
        print("Invalid number")

while True:
    print("\n1. Show Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Update Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        update_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice")