from Task import Task
from TaskManager import TaskManager

manager = TaskManager()
manager.load_tasks()

while True:
    print("CLI Task Manager")

    print("\n1.Add Task\n2.Delete Task\n3.View Tasks\n4.Task Completed\n5.Exit")
    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Enter A Valid number(1-5)")
        continue

    if(choice == 1 ):
        t = input("Enter Name of the task: ")
        p = input("Enter Priority of the task: ")
        task = Task(t, p)
        manager.add_task(task)
    elif(choice == 2):
        manager.view_task()
        d = int(input("Enter index of the task to delete: "))
        manager.delete_task(d)
    elif(choice == 3):
        manager.view_task()
    elif(choice == 4):
        c = input("Enter Task which is completed: ")
        manager.task_completed(c)
    elif(choice == 5):
        break
    else:
        print("Enter a valid option(1-5)!")
