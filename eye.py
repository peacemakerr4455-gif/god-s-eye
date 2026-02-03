import json
from datetime import datetime
from pathlib import Path

class AttendanceSystem:
    def __init__(self, filename="attendance.json"):
        self.filename = filename
        self.data = self.load_data()
    
    def load_data(self):
        if Path(self.filename).exists():
            with open(self.filename, 'r') as f:
                return json.load(f)
        return {}
    
    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    def mark_present(self, student_id, student_name):
        date = datetime.now().strftime("%Y-%m-%d")
        if student_id not in self.data:
            self.data[student_id] = {"name": student_name, "attendance": {}}
        self.data[student_id]["attendance"][date] = "Present"
        self.save_data()
        print(f"{student_name} marked present on {date}")
    
    def mark_absent(self, student_id, student_name):
        date = datetime.now().strftime("%Y-%m-%d")
        if student_id not in self.data:
            self.data[student_id] = {"name": student_name, "attendance": {}}
        self.data[student_id]["attendance"][date] = "Absent"
        self.save_data()
        print(f"{student_name} marked absent on {date}")
    
    def get_attendance(self, student_id):
        if student_id in self.data:
            return self.data[student_id]
        return None

# Example usage
if __name__ == "__main__":
    system = AttendanceSystem()
    
    system.mark_present("001", "John Doe")
    system.mark_absent("002", "Jane Smith")
    system.mark_present("001", "John Doe")
    
    print(system.get_attendance("001"))