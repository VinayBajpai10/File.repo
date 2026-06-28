while True:
    print("\nTO-DO LIST MANAGER: ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter new task: ")

        file = open("tasks.txt", "a")
        file.write("[ ] " + task + "\n")
        file.close()

        print("Task Added Successfully")

    elif choice == "2":
        try:
            file = open("tasks.txt", "r")
            tasks = file.readlines()
            file.close()

            if len(tasks) == 0:
                print("No Tasks Found")
            else:
                print("\nYour Tasks:")
                i = 1
                for task in tasks:
                    print(i, task.strip())
                    i += 1

        except:
            print("No Tasks Found!")

    elif choice == "3":
        file = open("tasks.txt", "r")
        tasks = file.readlines()
        file.close()

        i = 1
        for task in tasks:
            print(i, task.strip())
            i += 1

        num = int(input("Enter task number to mark complete: "))

        if 1 <= num <= len(tasks):
            tasks[num-1] = tasks[num-1].replace("[ ]", "[Done]")

            file = open("tasks.txt", "w")
            file.writelines(tasks)
            file.close()

            print("Task Completed")
        else:
            print("Invalid Task Number")

    elif choice == "4":
        file = open("tasks.txt", "r")
        tasks = file.readlines()
        file.close()

        i = 1
        for task in tasks:
            print(i, task.strip())
            i += 1

        num = int(input("Enter task number to delete: "))

        if 1 <= num <= len(tasks):
            del tasks[num-1]

            file = open("tasks.txt", "w")
            file.writelines(tasks)
            file.close()

            print("Task Deleted")
        else:
            print("Invalid Task Number")

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")