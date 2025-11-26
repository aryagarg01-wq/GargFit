"""
Database Models for GargFit Application

Author: Arya G
Date: November 2024

References:
- SQLAlchemy ORM patterns adapted from SQLAlchemy documentation (2024).
  https://docs.sqlalchemy.org/en/20/orm/
- Flask-Login UserMixin implementation from Flask-Login documentation (2024).
  https://flask-login.readthedocs.io/en/latest/#your-user-class
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    
    # Profile Fields
    onboarding_complete = db.Column(db.Boolean, default=False)
    age_group = db.Column(db.String(50))
    gender = db.Column(db.String(10))
    purpose = db.Column(db.String(50))
    experience = db.Column(db.String(50))
    height = db.Column(db.Float)
    weight = db.Column(db.Float)
    target_weight = db.Column(db.Float)
    activity_level = db.Column(db.String(50))
    age = db.Column(db.Integer)
    profile_pic = db.Column(db.String(200), default='default.jpg')
    
    # Gamification
    streak_count = db.Column(db.Integer, default=0)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    workouts = db.relationship('Workout', backref='user', lazy=True)
    meals = db.relationship('Meal', backref='user', lazy=True)
    goals = db.relationship('Goal', backref='user', lazy=True)

    def set_password(self, password):
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)

class Workout(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    type = db.Column(db.String(50))  # Strength, Cardio, HIIT, etc.
    duration = db.Column(db.Integer)  # in minutes
    notes = db.Column(db.Text)
    exercises = db.relationship('Exercise', backref='workout', lazy=True, cascade="all, delete-orphan")

class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workout.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)
    weight = db.Column(db.Float)  # in kg
    
class Meal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    name = db.Column(db.String(100), nullable=False) # e.g., "Breakfast"
    calories = db.Column(db.Integer)
    protein = db.Column(db.Float)
    carbs = db.Column(db.Float)
    fats = db.Column(db.Float)
    water_intake = db.Column(db.Float, default=0) # in liters (can be separate entry or daily sum)

class Goal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    goal_type = db.Column(db.String(50))  # weight, strength, endurance
    target_value = db.Column(db.Float)
    current_value = db.Column(db.Float)
    deadline = db.Column(db.Date)
    achieved = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

