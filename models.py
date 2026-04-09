from datetime import datetime
from typing import List, Dict, Any

class Student:
    def __init__(self, user_id: int, name: str, email: str, phone: str = ''):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.created_at = datetime.now()
        self.preferences = {}
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'created_at': self.created_at.isoformat(),
            'preferences': self.preferences
        }

class Course:
    def __init__(self, course_id: str, name: str, instructor: str, credits: int):
        self.course_id = course_id
        self.name = name
        self.instructor = instructor
        self.credits = credits
        self.created_at = datetime.now()
        self.description = ''
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'course_id': self.course_id,
            'name': self.name,
            'instructor': self.instructor,
            'credits': self.credits,
            'description': self.description,
            'created_at': self.created_at.isoformat()
        }

class Assignment:
    def __init__(self, assignment_id: str, course_id: str, title: str, due_date: str):
        self.assignment_id = assignment_id
        self.course_id = course_id
        self.title = title
        self.due_date = due_date
        self.created_at = datetime.now()
        self.description = ''
        self.submission_link = ''
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'assignment_id': self.assignment_id,
            'course_id': self.course_id,
            'title': self.title,
            'due_date': self.due_date,
            'description': self.description,
            'submission_link': self.submission_link,
            'created_at': self.created_at.isoformat()
        }

class Grade:
    def __init__(self, student_id: int, course_id: str, score: float, weight: float = 1.0):
        self.student_id = student_id
        self.course_id = course_id
        self.score = score
        self.weight = weight
        self.created_at = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'student_id': self.student_id,
            'course_id': self.course_id,
            'score': self.score,
            'weight': self.weight,
            'created_at': self.created_at.isoformat()
        }

class Notification:
    def __init__(self, user_id: int, title: str, message: str, notification_type: str):
        self.user_id = user_id
        self.title = title
        self.message = message
        self.notification_type = notification_type
        self.created_at = datetime.now()
        self.read = False
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'user_id': self.user_id,
            'title': self.title,
            'message': self.message,
            'type': self.notification_type,
            'read': self.read,
            'created_at': self.created_at.isoformat()
        }

class Event:
    def __init__(self, event_id: str, name: str, date: str, location: str):
        self.event_id = event_id
        self.name = name
        self.date = date
        self.location = location
        self.created_at = datetime.now()
        self.description = ''
        self.category = ''
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'event_id': self.event_id,
            'name': self.name,
            'date': self.date,
            'location': self.location,
            'description': self.description,
            'category': self.category,
            'created_at': self.created_at.isoformat()
        }

class Resource:
    def __init__(self, resource_id: str, title: str, url: str, category: str):
        self.resource_id = resource_id
        self.title = title
        self.url = url
        self.category = category
        self.created_at = datetime.now()
        self.description = ''
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'resource_id': self.resource_id,
            'title': self.title,
            'url': self.url,
            'category': self.category,
            'description': self.description,
            'created_at': self.created_at.isoformat()
        }

class Complaint:
    def __init__(self, complaint_id: str, student_id: int, title: str, description: str):
        self.complaint_id = complaint_id
        self.student_id = student_id
        self.title = title
        self.description = description
        self.created_at = datetime.now()
        self.status = 'open'
        self.priority = 'normal'
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'complaint_id': self.complaint_id,
            'student_id': self.student_id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'priority': self.priority,
            'created_at': self.created_at.isoformat()
        }

class StudyGroup:
    def __init__(self, group_id: str, name: str, course_id: str, creator_id: int):
        self.group_id = group_id
        self.name = name
        self.course_id = course_id
        self.creator_id = creator_id
        self.created_at = datetime.now()
        self.members = [creator_id]
        self.description = ''
    
    def add_member(self, student_id: int) -> None:
        if student_id not in self.members:
            self.members.append(student_id)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'group_id': self.group_id,
            'name': self.name,
            'course_id': self.course_id,
            'creator_id': self.creator_id,
            'members': self.members,
            'description': self.description,
            'created_at': self.created_at.isoformat()
        }

class Feedback:
    def __init__(self, feedback_id: str, student_id: int, subject: str, message: str):
        self.feedback_id = feedback_id
        self.student_id = student_id
        self.subject = subject
        self.message = message
        self.created_at = datetime.now()
        self.rating = 0
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'feedback_id': self.feedback_id,
            'student_id': self.student_id,
            'subject': self.subject,
            'message': self.message,
            'rating': self.rating,
            'created_at': self.created_at.isoformat()
        }