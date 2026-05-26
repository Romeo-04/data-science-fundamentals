import os
def is_duplicate(task):
    task = task.strip()
    with open("tasks.txt") as f:
        saved_tasks = list(f)
    
    for saved_task in saved_tasks:
        if saved_task.strip() == task:
            return True 
    return False
    
def write_task(task):
    task = task.strip()

    if (is_duplicate(task)):
        return print(f"{task} was already added.")
    else:
        with open("tasks.txt","a") as f:
            if os.path.exists("tasks.txt") and os.path.getsize("tasks.txt") == 0:
                f.write(f"{task}\n")
                print(f"{task} added.")
            else:
                f.write(f"\n{task}")
                print(f"{task} added.")

def read_task():
    with open("tasks.txt","r") as f:
        print(f.read())

def delete_task(task):
    with open("tasks.txt") as f:
        tasks = list(f)
    
    os.remove("tasks.txt")

    for newlist_task in tasks:
        newlist_task = newlist_task.strip()

        if newlist_task == task:
            continue
        else:
            if newlist_task == "":
                continue
            else:
                write_task(newlist_task.strip())

def clear_file():
    os.remove("tasks.txt")

while True:
    print("\n1. Add a task")
    print("2. Check your tasks")
    print("3. Delete a task")
    print("4. Clear the file")
    print("5. End operations\n")

    try:
        inp = int(input("What do you wanna do? "))
        
        if inp < 1 or inp > 5:
            print("Enter a valid operation.")
        else:
            match inp:
                case 1:
                    task = input("What do you want to add? ")
                    write_task(task)
                case 2:
                    print("here are your tasks: ")
                    read_task()
                case 3:
                    task = input("What do you want to remove? ")
                    delete_task(task)
                    print("task deleted.")
                case 4:
                    clear_file()
                    print("file cleared.")
                case 5:
                    break
    except ValueError:
        print("Please enter a valid input.")

