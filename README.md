[time_capsule_readme.md](https://github.com/user-attachments/files/35936186/time_capsule_readme.md)
# 4-time-capsule-py Time Capsule — Letters to Your Future Self

A menu-driven Python application that lets you write goals, predictions, or messages for your future self and seal them until a chosen unlock date (`DD-MM-YYYY`). Capsules stay locked across program restarts until on or after their unlock date.

## Features & Menu Options

| Option | Feature | Description |
| :--- | :--- | :--- |
| **1** | **Create a capsule** | Creates a capsule with a non-empty, unique title, a message, and a current or future unlock date (`DD-MM-YYYY`). |
| **2** | **View all capsules** | Lists all capsules with their unlock dates and status (**Locked** or **Ready**). Locked messages are never displayed in any menu option. |
| **3** | **Open a capsule** | Searches by title and displays the message if the capsule is **Ready** (on or after the unlock date), or shows how many days remain if it is still **Locked**. |
| **4** | **Next capsule to unlock** | Identifies and displays the locked capsule that will unlock soonest. |
| **5** | **Exit** | Saves capsules to file and exits the application cleanly; capsules are also loaded automatically on startup. |

## Project Structure

```text
time-capsule/
├── capsule.py          # Capsule class, date/lock logic, and file save/load helpers
├── main.py             # Menu-driven CLI loop, input validation, and error handling
├── capsules_manage.py  # Saved capsule data file (auto-created/loaded across runs)
└── README.md           # Project documentation
```

## Requirements & Setup

* **Python Version:** Python 3.8 or higher
* **Libraries Used:** Built-in Python standard library modules (`datetime`, `json`, `os`) — no external `pip` installation required.

### Running the Application

1. Place `capsule.py` and `main.py` in the same folder.
2. Run the program:

```bash
python main.py
```

## Sample Input & Output

*(Assuming today is `01-12-2026`)*

```text
==== TIME CAPSULE =====
1. Create a capsule
2. View all capsules
3. Open a capsule
4. Next capsule to unlock
5. Exit
Enter your choice:
>> 1
Enter title:
>> My 4th Semester Goal
Enter message:
>> Build one project on my own.
Enter unlock date (DD-MM-YYYY):
>> 15-01-2027
Capsule sealed.

Enter your choice:
>> 3
Enter title:
>> My 4th Semester Goal
This capsule is locked. Come back in 45 days.
```

After closing and reopening the program on `10-12-2026`:

```text
Enter your choice:
>> 3
Enter title:
>> My 4th Semester Goal
This capsule is locked. Come back in 36 days.
```

On or after `15-01-2027`, opening **My 4th Semester Goal** displays the saved message.

## Rules, Validation & Limitations

* **Input Validation:** Rejects empty titles, duplicate titles, past unlock dates, invalid date formats (`DD-MM-YYYY`), and missing data files gracefully.
* **Persistent Lock:** Unlock dates are stored and compared against the current date on every open/status check so locks survive closing and reopening the app.
* **Limitation:** Locking is enforced only inside the application. Anyone opening the saved capsule file directly can read the messages, so avoid storing private or sensitive information.
