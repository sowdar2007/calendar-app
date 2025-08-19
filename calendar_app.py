#!/usr/bin/env python3
"""
Calendar App with Task Scheduling and Reminders
A simple command-line calendar application for managing tasks and reminders.
"""

import json
import os
import datetime
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import threading
import time
import uuid

class Task:
    def __init__(self, title: str, description: str = "", date: str = "", time: str = "", 
                 reminder_minutes: int = 0, category: str = "General"):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.date = date
        self.time = time
        self.reminder_minutes = reminder_minutes
        self.category = category
        self.completed = False
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'date': self.date,
            'time': self.time,
            'reminder_minutes': self.reminder_minutes,
            'category': self.category,
            'completed': self.completed,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict):
        task = cls(data['title'], data['description'], data['date'], 
                  data['time'], data['reminder_minutes'], data['category'])
        task.id = data['id']
        task.completed = data['completed']
        task.created_at = data['created_at']
        return task

class CalendarApp:
    def __init__(self, data_file: str = "calendar_data.json"):
        self.data_file = os.path.join(os.path.dirname(__file__), data_file)
        self.tasks: List[Task] = []
        self.reminder_thread = None
        self.running = True
        self.load_data()
        self.start_reminder_system()
    
    def load_data(self):
        """Load tasks from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
        except Exception as e:
            print(f"Error loading data: {e}")
            self.tasks = []
    
    def save_data(self):
        """Save tasks to JSON file"""
        try:
            data = {'tasks': [task.to_dict() for task in self.tasks]}
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def add_task(self, title: str, description: str = "", date: str = "", 
                 time: str = "", reminder_minutes: int = 0, category: str = "General"):
        """Add a new task"""
        if date and not self.validate_date(date):
            print("Invalid date format. Please use YYYY-MM-DD")
            return False
        
        if time and not self.validate_time(time):
            print("Invalid time format. Please use HH:MM")
            return False
        
        task = Task(title, description, date, time, reminder_minutes, category)
        self.tasks.append(task)
        self.save_data()
        print(f"Task '{title}' added successfully!")
        return True
    
    def list_tasks(self, date_filter: str = "", category_filter: str = "", 
                   show_completed: bool = True):
        """List tasks with optional filters"""
        filtered_tasks = self.tasks
        
        if not show_completed:
            filtered_tasks = [t for t in filtered_tasks if not t.completed]
        
        if date_filter:
            filtered_tasks = [t for t in filtered_tasks if t.date == date_filter]
        
        if category_filter:
            filtered_tasks = [t for t in filtered_tasks if t.category.lower() == category_filter.lower()]
        
        if not filtered_tasks:
            print("No tasks found.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<8} {'Title':<20} {'Date':<12} {'Time':<8} {'Category':<12} {'Status':<10}")
        print("="*80)
        
        for task in sorted(filtered_tasks, key=lambda x: (x.date or '9999-99-99', x.time or '99:99')):
            status = "Done" if task.completed else "Pending"
            print(f"{task.id[:8]:<8} {task.title[:19]:<20} {task.date:<12} {task.time:<8} "
                  f"{task.category[:11]:<12} {status:<10}")
        
        print("="*80)
    
    def complete_task(self, task_id: str):
        """Mark a task as completed"""
        for task in self.tasks:
            if task.id.startswith(task_id):
                task.completed = True
                self.save_data()
                print(f"Task '{task.title}' marked as completed!")
                return True
        print("Task not found.")
        return False
    
    def delete_task(self, task_id: str):
        """Delete a task"""
        for i, task in enumerate(self.tasks):
            if task.id.startswith(task_id):
                deleted_task = self.tasks.pop(i)
                self.save_data()
                print(f"Task '{deleted_task.title}' deleted!")
                return True
        print("Task not found.")
        return False
    
    def view_task_details(self, task_id: str):
        """View detailed information about a task"""
        for task in self.tasks:
            if task.id.startswith(task_id):
                print(f"\n--- Task Details ---")
                print(f"ID: {task.id}")
                print(f"Title: {task.title}")
                print(f"Description: {task.description}")
                print(f"Date: {task.date}")
                print(f"Time: {task.time}")
                print(f"Category: {task.category}")
                print(f"Reminder: {task.reminder_minutes} minutes before")
                print(f"Status: {'Completed' if task.completed else 'Pending'}")
                print(f"Created: {task.created_at}")
                return True
        print("Task not found.")
        return False
    
    def get_today_tasks(self):
        """Get tasks for today"""
        today = datetime.now().strftime("%Y-%m-%d")
        today_tasks = [t for t in self.tasks if t.date == today and not t.completed]
        return today_tasks
    
    def get_upcoming_tasks(self, days: int = 7):
        """Get tasks for the next specified days"""
        today = datetime.now()
        future_date = today + timedelta(days=days)
        
        upcoming_tasks = []
        for task in self.tasks:
            if task.date and not task.completed:
                try:
                    task_date = datetime.strptime(task.date, "%Y-%m-%d")
                    if today <= task_date <= future_date:
                        upcoming_tasks.append(task)
                except ValueError:
                    continue
        
        return sorted(upcoming_tasks, key=lambda x: x.date)
    
    def validate_date(self, date_str: str) -> bool:
        """Validate date format YYYY-MM-DD"""
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False
    
    def validate_time(self, time_str: str) -> bool:
        """Validate time format HH:MM"""
        try:
            datetime.strptime(time_str, "%H:%M")
            return True
        except ValueError:
            return False
    
    def get_valid_time_input(self, prompt: str = "Time (HH:MM, optional): ") -> str:
        """Get time input with immediate validation"""
        while True:
            time_input = input(prompt).strip()
            if not time_input:  # Optional field
                return time_input
            if self.validate_time(time_input):
                return time_input
            print("Invalid time format. Please use HH:MM (e.g., 14:30, 09:15)")
            prompt = "Time (HH:MM, optional): "
    
    def start_reminder_system(self):
        """Start the reminder system in a background thread"""
        self.reminder_thread = threading.Thread(target=self.reminder_worker, daemon=True)
        self.reminder_thread.start()
    
    def reminder_worker(self):
        """Background worker for checking reminders"""
        while self.running:
            try:
                current_time = datetime.now()
                
                for task in self.tasks:
                    if (task.date and task.time and task.reminder_minutes > 0 
                        and not task.completed):
                        
                        try:
                            task_datetime = datetime.strptime(
                                f"{task.date} {task.time}", "%Y-%m-%d %H:%M"
                            )
                            reminder_time = task_datetime - timedelta(minutes=task.reminder_minutes)
                            
                            # Check if it's time for reminder (within 1 minute window)
                            if (reminder_time <= current_time <= 
                                reminder_time + timedelta(minutes=1)):
                                self.show_reminder(task)
                        
                        except ValueError:
                            continue
                
                time.sleep(60)  # Check every minute
            
            except Exception as e:
                print(f"Reminder system error: {e}")
                time.sleep(60)
    
    def show_reminder(self, task: Task):
        """Display a reminder for a task"""
        print(f"\n{'='*50}")
        print(f"REMINDER: {task.title}")
        print(f"Date: {task.date}")
        print(f"Time: {task.time}")
        print(f"Description: {task.description}")
        print(f"Category: {task.category}")
        print(f"{'='*50}\n")
    
    def shutdown(self):
        """Shutdown the application"""
        self.running = False
        self.save_data()
        print("Calendar app shutting down...")

def main():
    """Main CLI interface"""
    app = CalendarApp()
    
    print("Welcome to Calendar App!")
    print("Type 'help' for available commands or 'quit' to exit.\n")
    
    try:
        while True:
            command = input("calendar> ").strip().lower()
            
            if command == 'quit' or command == 'exit':
                break
            
            elif command == 'help':
                print("""
Available Commands:
  add          - Add a new task
  list         - List all tasks
  today        - Show today's tasks
  upcoming     - Show upcoming tasks (next 7 days)
  complete     - Mark a task as completed
  delete       - Delete a task
  details      - View task details
  categories   - List all categories
  help         - Show this help message
  quit/exit    - Exit the application
""")
            
            elif command == 'add':
                print("\n--- Add New Task ---")
                title = input("Title: ").strip()
                if not title:
                    print("Title is required!")
                    continue
                
                description = input("Description (optional): ").strip()
                date = input("Date (YYYY-MM-DD, optional): ").strip()
                time = app.get_valid_time_input()
                category = input("Category (optional): ").strip() or "General"
                
                reminder_str = input("Reminder (minutes before, optional): ").strip()
                reminder_minutes = 0
                if reminder_str:
                    try:
                        reminder_minutes = int(reminder_str)
                    except ValueError:
                        print("Invalid reminder minutes, setting to 0")
                
                app.add_task(title, description, date, time, reminder_minutes, category)
            
            elif command == 'list':
                date_filter = input("Filter by date (YYYY-MM-DD, optional): ").strip()
                category_filter = input("Filter by category (optional): ").strip()
                show_completed = input("Show completed tasks? (y/n, default: y): ").strip().lower()
                show_completed = show_completed != 'n'
                
                app.list_tasks(date_filter, category_filter, show_completed)
            
            elif command == 'today':
                today_tasks = app.get_today_tasks()
                if today_tasks:
                    print(f"\nToday's Tasks ({len(today_tasks)}):")
                    for task in today_tasks:
                        print(f"  - {task.title} ({task.time or 'No time'}) - {task.category}")
                else:
                    print("\nNo tasks for today!")
            
            elif command == 'upcoming':
                upcoming_tasks = app.get_upcoming_tasks()
                if upcoming_tasks:
                    print(f"\nUpcoming Tasks (Next 7 days):")
                    for task in upcoming_tasks:
                        print(f"  - {task.date} {task.time or ''} - {task.title} ({task.category})")
                else:
                    print("\nNo upcoming tasks!")
            
            elif command == 'complete':
                task_id = input("Enter task ID (first 8 characters): ").strip()
                if task_id:
                    app.complete_task(task_id)
            
            elif command == 'delete':
                task_id = input("Enter task ID (first 8 characters): ").strip()
                if task_id:
                    confirm = input(f"Are you sure you want to delete this task? (y/n): ").strip().lower()
                    if confirm == 'y':
                        app.delete_task(task_id)
            
            elif command == 'details':
                task_id = input("Enter task ID (first 8 characters): ").strip()
                if task_id:
                    app.view_task_details(task_id)
            
            elif command == 'categories':
                categories = set(task.category for task in app.tasks)
                if categories:
                    print("\nCategories:")
                    for category in sorted(categories):
                        count = len([t for t in app.tasks if t.category == category])
                        print(f"  - {category} ({count} tasks)")
                else:
                    print("\nNo categories found!")
            
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")
    
    except KeyboardInterrupt:
        print("\n")
    
    finally:
        app.shutdown()

if __name__ == "__main__":
    main()