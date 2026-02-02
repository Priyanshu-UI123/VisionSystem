import datetime
import os
import csv

class AttendanceLogger:
    def __init__(self, filename="attendance_log.csv"):
        self.filename = filename
        self.logged_names = set() # A temporary memory of who we saw today
        
        # Create the file with headers if it doesn't exist
        if not os.path.exists(self.filename):
            with open(self.filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Name", "Date", "Time"])

    def mark_attendance(self, name):
        """
        Logs the name if it hasn't been logged yet in this session.
        """
        if name == "Unknown":
            return # We don't log strangers

        # Check if we already logged this person continuously
        # (For a real system, you might reset this set every day)
        if name not in self.logged_names:
            now = datetime.datetime.now()
            date_str = now.strftime("%Y-%m-%d")
            time_str = now.strftime("%H:%M:%S")

            with open(self.filename, mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([name, date_str, time_str])
            
            self.logged_names.add(name)
            print(f"✅ Attendance Marked: {name} at {time_str}")