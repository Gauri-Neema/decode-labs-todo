def main():
    my_tasks = []

    print("=========================================")
    print("      DECODELABS TO-DO LIST ENGINE       ")
    print("=========================================")
    
    while True:
        print("\n--- MENU ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit Engine")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            task_input = input("Enter the task description: ").strip()
            if task_input:
                my_tasks.append(task_input)
                print(f"Success: '{task_input}' has been logged into memory.")
            else:
                print("Error: Task description cannot be empty!")
                
        elif choice == '2':
            print("\n================ CURRENT TASKS ================")
            if not my_tasks:
                print("[No tasks currently held in volatile storage]")
            else:
                for index, task in enumerate(my_tasks, start=1):
                    print(f"{index}. {task}")
            print("===============================================")
            
        elif choice == '3':
            print("\nShutting down engine. Volatile memory cleared.")
            print("Goodbye!")
            break
            
        else:
            print("Invalid selection! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()