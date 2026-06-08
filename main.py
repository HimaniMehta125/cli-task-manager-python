from task_manager import TaskManager

def main():
    tm = TaskManager()
    tm.load_tasks()

    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter task: ")
            tm.add_task(task)
            print("✅ Task added successfully!")

        elif choice == "2":
            print("\n📋 Your Tasks:")
            tm.view_tasks()

        elif choice == "3":
            print("\n📋 Tasks:")
            tm.view_tasks()
            try:
                idx = int(input("Enter task number to mark complete: ")) - 1
                tm.complete_task(idx)
                print("✔ Task marked as completed!")
            except:
                print("❌ Invalid input!")

        elif choice == "4":
            print("\n📋 Tasks:")
            tm.view_tasks()
            try:
                idx = int(input("Enter task number to delete: ")) - 1
                tm.delete_task(idx)
                print("🗑 Task deleted successfully!")
            except:
                print("❌ Invalid input!")

        elif choice == "5":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please select 1-5.")

if __name__ == "__main__":
    main()