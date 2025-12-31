from storage import load_tasks, save_tasks
from task_manager import add_task, list_tasks, mark_completed, delete_task


DATA_FILE = "data/tasks.json"


def print_menu() -> None:
    print("\n===ALKA_RANI -> TASK MANAGER ===")
    print("1) Add a new task")
    print("2) View tasks")
    print("3) Mark task as completed")
    print("4) Delete a task")
    print("5) Exit")


def show_tasks(tasks) -> None:
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nYour Tasks:")
    for t in tasks:
        status = "✅ Done" if t["completed"] else "🕒 Pending"
        desc = f" — {t['description']}" if t.get("description") else ""
        print(f"  [{t['id']}] {t['title']} ({status}){desc}")


def get_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            return int(raw)
        print("❌ Please enter a valid number.")


def main() -> None:
    tasks = load_tasks(DATA_FILE)

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("❌ Title cannot be empty.")
                continue
            description = input("Enter description (optional): ").strip()
            task = add_task(tasks, title, description)
            save_tasks(DATA_FILE, tasks)
            print(f"✅ Task added (ID: {task['id']})")

        elif choice == "2":
            show_tasks(list_tasks(tasks))

        elif choice == "3":
            task_id = get_int("Enter task ID to mark completed: ")
            if mark_completed(tasks, task_id):
                save_tasks(DATA_FILE, tasks)
                print("✅ Task marked as completed.")
            else:
                print("❌ Task ID not found.")

        elif choice == "4":
            task_id = get_int("Enter task ID to delete: ")
            if delete_task(tasks, task_id):
                save_tasks(DATA_FILE, tasks)
                print("🗑️ Task deleted.")
            else:
                print("❌ Task ID not found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()