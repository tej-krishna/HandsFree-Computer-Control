import re

def segment_tasks(command):
    """
    Breaks a sentence into smaller executable tasks
    """

    # Normalize text
    command = command.lower()

    # Common connectors
    connectors = r',|\band\b|\bthen\b|\bafter that\b|\balso\b|\bnext\b|\bfinally\b'

    # Split into tasks
    tasks = re.split(connectors, command)

    # Clean tasks
    tasks = [task.strip() for task in tasks if task.strip() != ""]

    return tasks


# 🔍 Testing
if __name__ == "__main__":
    test_command = input("Enter command: ")
    result = segment_tasks(test_command)

    print("\n🧠 Segmented Tasks:")
    for i, task in enumerate(result, 1):
        print(f"{i}. {task}")