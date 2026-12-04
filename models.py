from datetime import datetime, timezone
from flask_login import UserMixin
from extensions import db

def utcnow(): return datetime.now(timezone.utc)
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    reminders_enabled = db.Column(db.Boolean, default=False, nullable=False)
    email_verified_at = db.Column(db.DateTime(timezone=True))
class Course(db.Model):
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(30), default='')
    owner = db.relationship(User)
class Assignment(db.Model):
    __tablename__ = 'assignments'
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id', ondelete='RESTRICT'), nullable=False, index=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, default='')
    due_date = db.Column(db.Date, nullable=False, index=True)
    priority = db.Column(db.String(10), nullable=False)
    status = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=utcnow)
    updated_at = db.Column(db.DateTime(timezone=True), default=utcnow, onupdate=utcnow)
    course = db.relationship(Course)
    __table_args__ = (db.CheckConstraint("priority in ('High','Medium','Low')"), db.CheckConstraint("status in ('Pending','In Progress','Completed')"))
class Reminder(db.Model):
    __tablename__ = 'reminders'
    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignments.id', ondelete='CASCADE'), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    mode = db.Column(db.String(10), nullable=False)
    state = db.Column(db.String(15), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=utcnow)
    sent_at = db.Column(db.DateTime(timezone=True))
    __table_args__ = (db.UniqueConstraint('assignment_id','due_date','mode'),)
