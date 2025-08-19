#!/usr/bin/env python3
"""
Test script for Calendar App
"""

import os
import sys
from calendar_app import CalendarApp, Task

def test_calendar_app():
    """Test the calendar app functionality"""
    print("Testing Calendar App...")
    
    # Create a test app with a temporary data file
    test_data_file = "test_calendar_data.json"
    app = CalendarApp(test_data_file)
    
    try:
        # Test 1: Add a task
        print("\n1. Testing add task...")
        success = app.add_task(
            title="Test Task",
            description="This is a test task",
            date="2024-12-25",
            time="14:30",
            reminder_minutes=30,
            category="Test"
        )
        print(f"Add task result: {success}")
        
        # Test 2: List tasks
        print("\n2. Testing list tasks...")
        app.list_tasks()
        
        # Test 3: Get today's tasks
        print("\n3. Testing today's tasks...")
        today_tasks = app.get_today_tasks()
        print(f"Today's tasks count: {len(today_tasks)}")
        
        # Test 4: Get upcoming tasks
        print("\n4. Testing upcoming tasks...")
        upcoming_tasks = app.get_upcoming_tasks()
        print(f"Upcoming tasks count: {len(upcoming_tasks)}")
        
        # Test 5: Add a task for today
        print("\n5. Adding a task for today...")
        from datetime import datetime
        today = datetime.now().strftime("%Y-%m-%d")
        app.add_task(
            title="Today's Task",
            description="A task for today",
            date=today,
            time="16:00",
            category="Daily"
        )
        
        # Test 6: List today's tasks again
        print("\n6. Testing today's tasks after adding one...")
        today_tasks = app.get_today_tasks()
        print(f"Today's tasks count: {len(today_tasks)}")
        for task in today_tasks:
            print(f"  - {task.title} at {task.time}")
        
        # Test 7: Complete a task
        print("\n7. Testing complete task...")
        if app.tasks:
            first_task_id = app.tasks[0].id[:8]
            app.complete_task(first_task_id)
        
        # Test 8: View task details
        print("\n8. Testing view task details...")
        if app.tasks:
            first_task_id = app.tasks[0].id[:8]
            app.view_task_details(first_task_id)
        
        # Test 9: Test validation
        print("\n9. Testing validation...")
        print(f"Valid date test: {app.validate_date('2024-12-25')}")
        print(f"Invalid date test: {app.validate_date('invalid-date')}")
        print(f"Valid time test: {app.validate_time('14:30')}")
        print(f"Invalid time test: {app.validate_time('invalid-time')}")
        
        print("\nAll tests completed successfully!")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Clean up
        app.shutdown()
        if os.path.exists(test_data_file):
            os.remove(test_data_file)
            print(f"\nCleaned up test file: {test_data_file}")

if __name__ == "__main__":
    test_calendar_app()