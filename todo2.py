tasks = []


def show_tasks():
    if not tasks:
        print("Your tasklist is empty")
    else:
        for task in tasks:
            print(f"task - '{task}'")


def add_task():
    task = input("enter a new task: ")
    tasks.append(task)
    print(f"this task is added:  '{task}'")


def remove_task():
    show_tasks()
    number = int(input("enter the number of the task you want to remove: "))
    if 0 < number <= len(tasks):
        removed = tasks.pop(number-1)
        print(f" this task '{removed}' is removed")
    else:
        print("invalid input")


while True:
    print("1. show tasks, 2. add task 3. remove task 4. exit")
    choice = int(input("choose an option: "))
    if choice == 1:
        show_tasks()
    elif choice == 2:
        add_task()
    elif choice == 3:
        remove_task()
    elif choice == 4:
        print("Goodbye")
        break
    else:
        print("invalid option, please try again")
