tasks = []

def show_tasks():
    print(f"Your todo list")
    if not tasks:
        print("your todo list is empty")
    else:
        for i in range(0, len(tasks)):
            print(f"task - {tasks[i]}")

def add_task():
    input = task("please enter a task: ")
    tasks.append(task)
    print(f"this task has been added: '{task}'")

def remove_task():
    show_tasks()
    num = int(input("Enter the number of the task you want to remove"))
    if 0 < num <=len(tasks):
        removed = task.pop(num-1)
        print(f"Removed '{removed}' from the tode list")
    else:
        print("invalid input, please try again")

while True:
    print("\nOptions: 1.Show 2.Add 3.Remove 4.Exit")
    choice = input("Choose an option: ")

    if choice == '1':
        show_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        print("GoodBye")
        break
    else:
        print("invalid input, please try again")




