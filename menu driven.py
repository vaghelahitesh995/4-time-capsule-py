from capsule import DATE_FORMAT, TimeCapsuleManager, parse_dd_mm_yyyy


def prompt_non_empty(prompt_text: str) -> str:
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def prompt_unlock_date(manager: TimeCapsuleManager) -> object:
    while True:
        raw_date = input(f"Enter unlock date ({DATE_FORMAT}):\n>> ").strip()
        try:
            parsed = parse_dd_mm_yyyy(raw_date)
            from datetime import date

            if parsed < date.today():
                print("Unlock date cannot be in the past. Please enter today or a future date.")
                continue
            return parsed
        except ValueError as err:
            print(f"Error: {err}")


def print_menu() -> None:
    print("\nTIME CAPSULE =====")
    print("1. Create a capsule")
    print("2. View all capsules")
    print("3. Open a capsule")
    print("4. Next capsule to unlock")
    print("5. Exit")


def main() -> None:
    storage_file = input("Enter capsule file name (default: capsules.json):\n>> ").strip()
    if not storage_file:
        storage_file = "capsules.json"

    try:
        manager = TimeCapsuleManager(storage_file=storage_file)
    except RuntimeError as err:
        print(f"Error loading file: {err}")
        return

    if manager.capsules:
        print(f"Loaded {len(manager.capsules)} capsule(s) from '{manager.storage_file}'.")

    while True:
        print_menu()
        choice = input("Enter your choice:\n>> ").strip()

        if choice == "1":
            while True:
                title = prompt_non_empty("Enter title:\n>> ")
                if manager.title_exists(title):
                    print(f"A capsule with title '{title}' already exists. Enter a unique title.")
                else:
                    break

            message = prompt_non_empty("Enter message:\n>> ")
            unlock_date = prompt_unlock_date(manager)

            try:
                manager.create_capsule(
                    title=title,
                    message=message,
                    unlock_date_input=unlock_date,
                )
                print("Capsule sealed.")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            if not manager.capsules:
                print("No capsules found.")
            else:
                print("\n--- All Capsules ---")
                for idx, cap in enumerate(manager.capsules, start=1):
                    print(
                        f"{idx}. {cap.title} | Unlock Date: {cap.unlock_date_str()} | Status: {cap.status()}"
                    )

        elif choice == "3":
            if not manager.capsules:
                print("No capsules available to open.")
                continue

            title = prompt_non_empty("Enter title:\n>> ")
            capsule = manager.find_capsule_by_title(title)
            if capsule is None:
                print(f"No capsule found with title '{title}'.")
                continue

            if capsule.is_ready():
                print(f"\n--- {capsule.title} (Unlocked on {capsule.unlock_date_str()}) ---")
                print(capsule.message)
            else:
                days = capsule.days_remaining()
                day_word = "day" if days == 1 else "days"
                print(f"This capsule is locked. Come back in {days} {day_word}.")

        elif choice == "4":
            next_cap = manager.next_locked_capsule()
            if next_cap is None:
                print("No locked capsules remaining.")
            else:
                days = next_cap.days_remaining()
                day_word = "day" if days == 1 else "days"
                print(
                    f"Next capsule to unlock: {next_cap.title} "
                    f"(Unlock Date: {next_cap.unlock_date_str()}, in {days} {day_word})"
                )

        elif choice == "5":
            try:
                saved_path = manager.save_capsules()
                print(f"Capsules saved to '{saved_path}'. Goodbye!")
            except Exception as err:
                print(f"Error saving capsules: {err}")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
