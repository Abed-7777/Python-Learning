def add_task(tasks, text):
    """Add a new task to the list and return the updated list."""
    tasks.append({"text": text, "done": False}) 
    return tasks 

def mark_done(tasks, idx):
    """Mark task at idx (0-based) as done and return the updated list.
    If idx is invalid, return the list unchanged."""
    if 0 <= idx < len(tasks):
        tasks[idx]["done"] = True 
    return tasks 

def remove_task(tasks, idx):
    """Remove task at idx (0-based) and return the updated list.
    If idx is invalid, return the list unchanged."""
    if 0 <= idx < len(tasks):
        tasks.pop(idx)
    return tasks     

def show_tasks(tasks):
    """Print numbered list like '1. buy milk'.
    Print 'No tasks yet.' if the list is empty."""
    if not tasks:
        print("NO tasks")
        return
    for i, task in enumerate(tasks, start = 1):
        status = "[x]" if task["done"] else "[]"
        print(f"{i}. {status} {task['text']}")

def main():
    """Loop: read a command, dispatch it, repeat.
    Commands: 'add <text>', 'done <n>', 'remove <n>', 'show', 'quit'."""
    tasks = []
    while True:
        cmd = input("> ").strip() 
        if cmd == "quit":
            break
        if not cmd:
            continue  
        
        parts = cmd.split(maxsplit = 1)
        command = parts[0]

        if command == "add": 
            if len(parts) == 2:   
                tasks = add_task(tasks, parts[1])  
            else: 
                print("Usage: add <text>")
        elif command == "done":
            if len(parts) == 2:
                try:
                    n = int(parts[1]) 
                    if n < 1:
                        print("Usage: done <n> - n starts at 1") 
                    else: 
                        tasks = mark_done(tasks, n - 1) 
                except (ValueError, IndexError): 
                    print("Usage: done <n> - n must be a valid number")     
            else: 
                print("Usage: done <n>") 
                
        elif command == "remove":
            if len(parts) == 2:
                try:
                    n = int(parts[1])
                    if n < 1:
                        print("Usage: remove <n> - n starts at 1")
                    else: 
                        tasks = remove_task(tasks, n - 1) 
                        
                except (ValueError, IndexError):
                    print("Usage: remove <n> - n must be a valid number")     
            else: 
                print("Usage: remove <n>")  
        elif command == "show":
            show_tasks(tasks)
             
        else: 
            print("Unknown command:", command)                    
        
main() 

