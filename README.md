# Python Task Manager with Alarm

A menu-driven task management application built using Python that helps users organize tasks, manage scheduled dates and times, and set alarm notifications.

## Features

- Add and manage daily tasks.
- Assign dates and times to tasks.
- Display tasks in tabular format using Pandas.
- Set alarm notifications with audio playback.

## Technologies Used

- Python
- Pandas
- Datetime
- Playsound

## Project Structure

```text
Python-Task-Manager/
├── to_do.py
├── alarm.mp3
└── README.md
```

## How to Run

1. Clone this repository.
2. Install the required dependencies:

   ```bash
   pip install pandas playsound
   ```

3. Run the application:

   ```bash
   python to_do.py
   ```

## Note

Tasks are stored in memory and are not permanently saved after exiting the application.

## Future Improvements

- Permanent task storage.
- Integration of alarms with scheduled tasks.
- Graphical user interface (GUI).