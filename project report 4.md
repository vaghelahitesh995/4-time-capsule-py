# project 4 time capsule python
# Problem
People often write down goals, predictions, or reflections for their future selves but lose track of them or read them too early. 
A structured, menu-driven application is needed to seal dated messages, enforce unlock dates (DD-MM-YYYY), 
persist capsules across restarts, and prevent premature viewing.

# Method
Core Data Structures & OOP: Designed a Capsule class storing each capsule's title, message, and unlock date, managed in a list of capsules and serialized as dictionaries for file storage.
Menu & Date Logic: Built a loop-driven menu supporting capsule creation, viewing all capsule statuses (Locked or Ready), opening capsules (showing the message if on or after the unlock date, or the remaining days if locked), and finding the next capsule to unlock.
Persistence & Validation: Saved and loaded capsule data via file handling so locks survive restarts by comparing stored unlock dates against the current date, while handling empty titles, duplicate titles, past dates, invalid date formats, and missing files.

# Results
Capsules are created with non-empty, unique titles and valid future/current unlock dates (DD-MM-YYYY), and remain sealed until or after their unlock date.
Viewing all capsules displays titles, unlock dates, and Locked/Ready status without leaking locked messages.
Opening a locked capsule reports exact remaining days, reopening after closing or advancing the date recalculates lock status accurately from the saved file, and opening a ready capsule reveals the message.

# Limitations
Application-Level Lock Only: Lock enforcement only happens inside the Python program; anyone who opens the saved capsule file directly can read the stored messages, so private or sensitive information should not be stored.
System Clock Dependency: Date comparisons and remaining-day counts rely on the current date reported by the host system.

# Conclusion
Time Capsule - Letters to Your Future Self demonstrates practical use of classes, lists, dictionaries, loops, date comparisons, file handling, and exception handling in Python.
It provides a reliable, persistent way to store future-dated notes and milestones while keeping locked messages hidden until their unlock date arrives
