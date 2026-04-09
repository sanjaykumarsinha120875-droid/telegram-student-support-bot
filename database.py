import json

class Database:
    def __init__(self, filename='database.json'):
        self.filename = filename
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, 'r') as file:
                self.data = json.load(file)
        except FileNotFoundError:
            self.data = {}
        except json.JSONDecodeError:
            self.data = {}

    def save_data(self):
        with open(self.filename, 'w') as file:
            json.dump(self.data, file, indent=4)

    def add_student(self, student_id, student_info):
        self.data.setdefault('students', {})[student_id] = student_info
        self.save_data()

    def add_course(self, course_id, course_info):
        self.data.setdefault('courses', {})[course_id] = course_info
        self.save_data()

    def add_assignment(self, assignment_id, assignment_info):
        self.data.setdefault('assignments', {})[assignment_id] = assignment_info
        self.save_data()

    def add_grade(self, student_id, course_id, grade):
        self.data.setdefault('grades', {})[student_id] = {
            'course_id': course_id,
            'grade': grade
        }
        self.save_data()

    def add_notification(self, notification):
        self.data.setdefault('notifications', []).append(notification)
        self.save_data()

    def add_event(self, event):
        self.data.setdefault('events', []).append(event)
        self.save_data()

    def add_resource(self, resource):
        self.data.setdefault('resources', []).append(resource)
        self.save_data()

    def add_complaint(self, complaint):
        self.data.setdefault('complaints', []).append(complaint)
        self.save_data()

    def add_study_group(self, study_group):
        self.data.setdefault('study_groups', []).append(study_group)
        self.save_data()

    def add_feedback(self, feedback):
        self.data.setdefault('feedback', []).append(feedback)
        self.save_data()

    def get_students(self):
        return self.data.get('students', {})

    def get_courses(self):
        return self.data.get('courses', {})

    def get_assignments(self):
        return self.data.get('assignments', {})

    def get_grades(self):
        return self.data.get('grades', {})

    def get_notifications(self):
        return self.data.get('notifications', [])

    def get_events(self):
        return self.data.get('events', [])

    def get_resources(self):
        return self.data.get('resources', [])

    def get_complaints(self):
        return self.data.get('complaints', [])

    def get_study_groups(self):
        return self.data.get('study_groups', [])

    def get_feedback(self):
        return self.data.get('feedback', [])
