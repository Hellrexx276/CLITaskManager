# CLI Task Manager

A command-line task management application built in Python using Object-Oriented Programming (OOP), JSON file storage, and exception handling.

## Features

* Add new tasks
* View all tasks
* Delete tasks by index
* Mark tasks as completed
* Set task priorities (High, Medium, Low)
* Automatically sort tasks by priority
* Save tasks to a JSON file
* Load saved tasks when the application starts
* Handle invalid user input gracefully

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* JSON
* Git & GitHub

## Project Structure

```text
CLITaskManager/
│
├── Main.py
├── Task.py
├── TaskManager.py
├── tasks.json
└── README.md
```

### File Descriptions

* **Main.py** – Handles the user interface and menu system.
* **Task.py** – Defines the Task class and priority logic.
* **TaskManager.py** – Manages task operations such as adding, deleting, viewing, saving, and loading tasks.
* **tasks.json** – Stores task data persistently between program runs.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/Hellrexx276/CLITaskManager.git
```

2. Navigate to the project folder:

```bash
cd CLITaskManager
```

3. Run the application:

```bash
python Main.py
```

## Example Usage

```text
CLI Task Manager

1. Add Task
2. Delete Task
3. View Tasks
4. Task Completed
5. Exit
```

Example task list:

```text
1. Learn Django | Status: Pending | Priority: high
2. Learn SQL | Status: Completed | Priority: medium
3. Go Gym | Status: Pending | Priority: low
```

## Concepts Practiced

Through this project, I practiced:

* Classes and Objects
* Encapsulation
* Lists and Dictionaries
* Functions and Methods
* File Handling
* JSON Serialization and Deserialization
* Exception Handling
* Modular Project Structure
* Git and GitHub Workflow

## Future Improvements

* Due dates for tasks
* Task categories
* Search functionality
* SQLite database integration
* GUI version using Tkinter or PyQt
* Web version using Django

## Author

**Sumit Rangnekar**

GitHub: https://github.com/Hellrexx276
