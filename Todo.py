tasks = []
program = True

while program:
    res = input(
        "What types of tasks do you want to do today? \n Enter one of the following: \n Add \n View \n Delete \n Quit \n"
    )
    if res.lower() == "add":
        newTask = input("Which task do you want to add? \n")
        tasks.append(newTask)
    elif res.lower() == "view":
        print("Sure, here are your current tasks \n")
        print(tasks)
    elif res.lower() == "delete":
        removeTask = input("Which task do you want to remove? \n")
        tasks.remove(removeTask)
        print(f"removed ${removeTask}")
    elif res.lower() == "quit":
        print("Goodbye!")
        break
    else:
        print("Enter a valid task command \n")
