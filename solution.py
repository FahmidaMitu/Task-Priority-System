import json
import os

class TaskManager:
    def __init__(self):
        # File name where tasks will be stored
        self.file_name = "tasks.json"
        
        # Load existing tasks from file (if exists)
        self.tasks = self.load_tasks()

    def load_tasks(self):
        # Check if file exists
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                try:
                    # Load tasks from JSON file
                    return json.load(file)
                except:
                    # Return empty list if file is empty/corrupted
                    return []
        return []

    def save_tasks(self):
        # Save tasks list into JSON file
        with open(self.file_name, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self):
        # Take user input for new task including priority
        title = input("Enter Title: ")
        description = input("Enter Description: ")
        priority = input("Enter Priority (High/Medium/Low): ")

        # Create task dictionary with priority field
        task = {
            "title": title,
            "description": description,
            "priority": priority
        }

        # Add task to list and save
        self.tasks.append(task)
        self.save_tasks()

        print("Task added successfully!\n")

    def view_tasks(self):
        # Check if task list is empty
        if not self.tasks:
            print("No tasks available.\n")
            return

        print("\nYour Tasks:")

        # Display all tasks with numbering and priority status
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task['title']} - {task['description']} [{task['priority']} Priority]")
        print()

    def delete_task(self):
        # Show current tasks before deleting
        self.view_tasks()

        if not self.tasks:
            return

        try:
            # Take task number from user
            num = int(input("Enter task number to delete: "))

            # Validate input range
            if 1 <= num <= len(self.tasks):
                deleted = self.tasks.pop(num - 1)
                self.save_tasks()
                print(f"Deleted: {deleted['title']}\n")
            else:
                print("Invalid number!\n")

        except:
            print("Invalid input!\n")

    def update_task_priority(self):
        # Show current tasks before updating
        self.view_tasks()

        if not self.tasks:
            return

        try:
            # Take task number to update its priority
            num = int(input("Enter task number to update priority: "))

            # Validate input range
            if 1 <= num <= len(self.tasks):
                new_priority = input("Enter new priority (High/Medium/Low): ")
                
                # Update the priority field of the selected task
                self.tasks[num - 1]['priority'] = new_priority
                self.save_tasks()
                print("Task priority updated successfully!\n")
            else:
                print("Invalid number!\n")
        except:
            print("Invalid input!\n")


def main():
    # Create TaskManager object
    manager = TaskManager()

    # Loop to keep program running
    while True:
        print("===== Task Tracker =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Update Task Priority")
        print("5. Exit")

        # Take user choice
        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_task()
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.delete_task()
        elif choice == "4":
            manager.update_task_priority()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!\n")


# Run the program
if __name__ == "__main__":
    main()