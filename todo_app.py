import os
import sys

# ── Colour helpers (graceful fallback on Windows without ANSI) ─────────────
if sys.platform == "win32":
    os.system("color")          # enable ANSI on Windows 10+

GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
RED    = "\033[91m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

# ── Data ───────────────────────────────────────────────────────────────────
tasks: list[dict] = []          # [{"title": str, "done": bool}]

# ── Helpers ────────────────────────────────────────────────────────────────
def clear():
    os.system("cls" if sys.platform == "win32" else "clear")

def header():
    print(f"{BOLD}{CYAN}{'═'*50}{RESET}")
    print(f"{BOLD}{CYAN}        ✅  MY TO-DO LIST APP  ✅{RESET}")
    print(f"{BOLD}{CYAN}{'═'*50}{RESET}")

def progress_bar(done: int, total: int, width: int = 30) -> str:
    """Return a coloured progress bar string."""
    if total == 0:
        pct = 0.0
        filled = 0
    else:
        pct = done / total
        filled = round(pct * width)

    bar   = "█" * filled + "░" * (width - filled)
    colour = GREEN if pct == 1.0 else YELLOW if pct >= 0.5 else RED
    return f"{colour}[{bar}]{RESET} {done}/{total} ({pct*100:.0f}%)"

def show_tasks():
    """Print all tasks with their status."""
    done_count = sum(1 for t in tasks if t["done"])
    total      = len(tasks)

    print()
    if not tasks:
        print(f"  {YELLOW}No tasks yet — add one below!{RESET}\n")
    else:
        print(f"  {BOLD}Your Tasks:{RESET}")
        for i, task in enumerate(tasks, 1):
            tick   = f"{GREEN}✔{RESET}" if task["done"] else f"{RED}○{RESET}"
            title  = f"\033[9m{task['title']}\033[0m" if task["done"] else task["title"]
            status = f"{GREEN}(done){RESET}" if task["done"] else f"{YELLOW}(pending){RESET}"
            print(f"  {i:>2}. {tick} {title} {status}")
        print()
        print(f"  Progress: {progress_bar(done_count, total)}")
    print()

def menu():
    print(f"  {BOLD}Options:{RESET}")
    print("   [1] Add a task")
    print("   [2] Mark task as done")
    print("   [3] Remove a task")
    print("   [4] Clear all tasks")
    print("   [0] Quit")
    print()

# ── Actions ────────────────────────────────────────────────────────────────
def add_task():
    title = input("  Task name: ").strip()
    if not title:
        print(f"  {RED}Task name cannot be empty.{RESET}")
        return
    tasks.append({"title": title, "done": False})
    print(f"  {GREEN}✔ Added: \"{title}\"{RESET}")

def mark_done():
    show_tasks()
    if not tasks:
        return
    pending = [i for i, t in enumerate(tasks) if not t["done"]]
    if not pending:
        print(f"  {GREEN}All tasks are already done! 🎉{RESET}")
        return
    try:
        n = int(input("  Mark task # as done: "))
        if 1 <= n <= len(tasks):
            if tasks[n-1]["done"]:
                print(f"  {YELLOW}Task already marked done.{RESET}")
            else:
                tasks[n-1]["done"] = True
                print(f"  {GREEN}✔ Completed: \"{tasks[n-1]['title']}\"{RESET}")
        else:
            print(f"  {RED}Invalid number.{RESET}")
    except ValueError:
        print(f"  {RED}Please enter a number.{RESET}")

def remove_task():
    show_tasks()
    if not tasks:
        return
    try:
        n = int(input("  Remove task #: "))
        if 1 <= n <= len(tasks):
            removed = tasks.pop(n - 1)
            print(f"  {RED}✖ Removed: \"{removed['title']}\"{RESET}")
        else:
            print(f"  {RED}Invalid number.{RESET}")
    except ValueError:
        print(f"  {RED}Please enter a number.{RESET}")

def clear_all():
    confirm = input("  Delete ALL tasks? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        tasks.clear()
        print(f"  {RED}All tasks cleared.{RESET}")
    else:
        print("  Cancelled.")

# ── Main loop ──────────────────────────────────────────────────────────────
def main():
    actions = {
        "1": add_task,
        "2": mark_done,
        "3": remove_task,
        "4": clear_all,
    }

    while True:
        clear()
        header()
        show_tasks()
        menu()

        choice = input("  Choose an option: ").strip()

        if choice == "0":
            clear()
            header()
            print(f"\n  {GREEN}Thanks for using To-Do List App. Goodbye! 👋{RESET}\n")
            break
        elif choice in actions:
            print()
            actions[choice]()
            input("\n  Press ENTER to continue…")
        else:
            print(f"  {RED}Invalid option. Please choose 0-4.{RESET}")
            input("  Press ENTER to continue…")

if __name__ == "__main__":
    main()
