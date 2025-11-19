# A list to store the tasks
tasks = []

def add_task(task_name):
    """Adds a new task to the list."""
    tasks.append(task_name)
    print(f"Added task: '{task_name}'")

# Test the function
if __name__ == "__main__":
    add_task("Buy groceries")
    add_task("Study Python")
    print(tasks)
