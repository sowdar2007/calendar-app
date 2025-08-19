# Calendar App

A simple command-line calendar application for managing tasks and reminders built in Python.

## Features

- ✅ Add, view, complete, and delete tasks
- 📅 Schedule tasks with dates and times
- ⏰ Set reminders that notify you before tasks
- 🏷️ Organize tasks by categories
- 💾 Persistent data storage (JSON file)
- 🔍 Filter tasks by date, category, and completion status
- 📆 View today's tasks and upcoming tasks

## Installation

1. Clone or download this repository
2. Navigate to the calendar-app directory
3. Run the application with Python 3:

```bash
python calendar_app.py
```

## Usage

### Basic Commands

- `add` - Add a new task with optional date, time, and reminder
- `list` - List all tasks with optional filters
- `today` - Show today's tasks
- `upcoming` - Show tasks for the next 7 days
- `complete` - Mark a task as completed
- `delete` - Delete a task
- `details` - View detailed information about a task
- `categories` - List all task categories
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Adding Tasks

When adding a task, you can specify:
- **Title** (required): Brief description of the task
- **Description** (optional): Detailed description
- **Date** (optional): Format YYYY-MM-DD (e.g., 2024-12-25)
- **Time** (optional): Format HH:MM (e.g., 14:30)
- **Category** (optional): Custom category for organization
- **Reminder** (optional): Minutes before the task to show reminder

### Examples

```
calendar> add
Title: Doctor appointment
Description: Annual checkup with Dr. Smith
Date (YYYY-MM-DD): 2024-12-20
Time (HH:MM): 14:30
Category: Health
Reminder (minutes before): 60
```

### Reminders

The app runs a background reminder system that checks every minute for upcoming tasks. When it's time for a reminder, you'll see a notification with task details.

## Data Storage

Tasks are automatically saved to `calendar_data.json` in the same directory as the application. The file is created automatically when you add your first task.

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses standard library only)

## File Structure

```
calendar-app/
├── calendar_app.py     # Main application file
├── README.md          # This file
└── calendar_data.json # Data file (created automatically)
```