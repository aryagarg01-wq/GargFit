"""
GargFit - Fitness Tracker Application
Main application file containing Flask routes and business logic

Author: Arya G
Date: November 2025

References:
- Flask framework structure adapted from Grinberg, M. (2018). Flask Web Development (2nd ed.). O'Reilly Media.
- User authentication implementation based on Flask-Login documentation (2024). https://flask-login.readthedocs.io/
- Database models inspired by SQLAlchemy documentation (2024). https://docs.sqlalchemy.org/
"""
import os
from flask import Flask, session, redirect, url_for, request, render_template, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
# Flask-Login for user session management - adapted from Flask-Login documentation (2024)
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime
from recommendations import get_recommendations
from dotenv import load_dotenv

from models import db, User, Workout, Exercise, Meal, Goal

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
# Secret key from environment variable or default for development
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

basedir = os.path.abspath(os.path.dirname(__file__))

# Database configuration - use PostgreSQL in production, SQLite in development
database_url = os.environ.get('DATABASE_URL')
if database_url:
    # Render provides DATABASE_URL, but we need to handle postgres:// vs postgresql://
    if database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
else:
    # Development: use SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'fitness.db')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'static/images')

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Initialize database tables
with app.app_context():
    db.create_all()

# -----------------------
# Routes
# -----------------------
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            if not user.onboarding_complete:
                return redirect(url_for('onboarding'))
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    User registration route
    Password hashing implementation adapted from:
    Werkzeug Security documentation (2024). Password Hashing.
    https://werkzeug.palletsprojects.com/en/stable/utils/#werkzeug.security.generate_password_hash
    """
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return render_template('register.html')
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        return redirect(url_for('onboarding'))
    
    return render_template('register.html')

@app.route('/onboarding', methods=['GET', 'POST'])
@login_required
def onboarding():
    if request.method == 'POST':
        current_user.purpose = request.form.get('purpose')
        current_user.activity_level = request.form.get('activity_level')
        current_user.age = int(request.form.get('age'))
        current_user.height = int(request.form.get('height'))
        current_user.weight = float(request.form.get('weight'))
        current_user.target_weight = float(request.form.get('target_weight'))
        current_user.onboarding_complete = True
        db.session.commit()
        return redirect(url_for('dashboard'))
    
    return render_template('onboarding.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """
    Main dashboard route
    Chart.js integration pattern adapted from:
    Chart.js documentation (2024). Getting Started.
    https://www.chartjs.org/docs/latest/getting-started/
    """
    recommendations = get_recommendations(current_user.purpose)
    
    # Get recent workouts for chart
    workouts = Workout.query.filter_by(user_id=current_user.id).order_by(Workout.date.asc()).limit(7).all()
    dates = [w.date.strftime('%a') for w in workouts]
    durations = [w.duration for w in workouts]
    
    # Motivational quotes
    quotes = [
        {"text": "The only bad workout is the one that didn't happen.", "author": "Unknown"},
        {"text": "Your body can stand almost anything. It's your mind you have to convince.", "author": "Unknown"},
        {"text": "Take care of your body. It's the only place you have to live.", "author": "Jim Rohn"},
        {"text": "The difference between try and triumph is a little umph.", "author": "Marvin Phillips"},
        {"text": "Success is what comes after you stop making excuses.", "author": "Luis Galarza"},
        {"text": "Don't wish for it. Work for it.", "author": "Unknown"},
        {"text": "Sweat is fat crying.", "author": "Unknown"},
        {"text": "You don't have to be extreme, just consistent.", "author": "Unknown"},
        {"text": "The body achieves what the mind believes.", "author": "Unknown"},
        {"text": "Strive for progress, not perfection.", "author": "Unknown"}
    ]
    
    # Select quote based on day of year for consistency
    import datetime
    day_of_year = datetime.datetime.now().timetuple().tm_yday
    daily_quote = quotes[day_of_year % len(quotes)]
    
    return render_template('dashboard.html', 
                         user=current_user, 
                         recommendations=recommendations,
                         dates=dates,
                         durations=durations,
                         quote=daily_quote)

@app.route('/recommendation/<category>')
@login_required
def recommendation_detail(category):
    recommendations = get_recommendations(current_user.purpose)
    
    if category not in recommendations:
        return redirect(url_for('dashboard'))
        
    detail_content = recommendations[category]
    return render_template('detail.html', user=current_user, category=category, content=detail_content)

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        current_user.height = float(request.form.get('height')) if request.form.get('height') else None
        current_user.weight = float(request.form.get('weight')) if request.form.get('weight') else None
        current_user.target_weight = float(request.form.get('target_weight')) if request.form.get('target_weight') else None
        current_user.activity_level = request.form.get('activity_level')
        
        # Handle Profile Pic Upload
        if 'profile_pic' in request.files:
            file = request.files['profile_pic']
            if file and file.filename != '':
                filename = secure_filename(file.filename)
                # Ensure unique filename to prevent caching issues
                import uuid
                unique_filename = str(uuid.uuid4()) + "_" + filename
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
                current_user.profile_pic = unique_filename
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile'))
    
    return render_template('profile.html', user=current_user)

@app.route('/tracking')
@login_required
def tracking():
    workouts = Workout.query.filter_by(user_id=current_user.id).order_by(Workout.date.desc()).limit(10).all()
    return render_template('tracking.html', user=current_user, workouts=workouts)

@app.route('/log_workout', methods=['POST'])
@login_required
def log_workout():
    type = request.form.get('type')
    duration = request.form.get('duration')
    notes = request.form.get('notes')
    
    workout = Workout(user_id=current_user.id, type=type, duration=duration, notes=notes)
    db.session.add(workout)
    
    # Update streak logic (simplified for now)
    current_user.streak_count += 1
    
    db.session.commit()
    flash('Workout logged successfully!', 'success')
    return redirect(url_for('tracking'))

@app.route('/nutrition')
@login_required
def nutrition():
    # Get today's meals
    today = datetime.utcnow().date()
    meals = Meal.query.filter(
        Meal.user_id == current_user.id,
        db.func.date(Meal.date) == today
    ).all()
    
    # Calculate totals
    today_calories = sum(meal.calories for meal in meals)
    today_protein = sum(meal.protein for meal in meals)
    today_carbs = sum(meal.carbs for meal in meals)
    today_fats = sum(meal.fats for meal in meals)
    
    return render_template('nutrition.html', 
                         user=current_user, 
                         meals=meals,
                         today_calories=today_calories,
                         today_protein=today_protein,
                         today_carbs=today_carbs,
                         today_fats=today_fats)

@app.route('/log_nutrition', methods=['POST'])
@login_required
def log_nutrition():
    name = request.form.get('name')
    calories = int(request.form.get('calories'))
    protein = float(request.form.get('protein')) if request.form.get('protein') else 0
    carbs = float(request.form.get('carbs')) if request.form.get('carbs') else 0
    fats = float(request.form.get('fats')) if request.form.get('fats') else 0
    
    meal = Meal(user_id=current_user.id, name=name, calories=calories, protein=protein, carbs=carbs, fats=fats)
    db.session.add(meal)
    db.session.commit()
    
    flash('Meal logged successfully!', 'success')
    return redirect(url_for('nutrition'))

@app.route('/exercises')
@login_required
def exercises():
    # Detailed exercise data
    all_exercises = [
        {
            'name': 'Push Ups',
            'difficulty': 'beginner',
            'muscle_group': 'Chest, Triceps, Shoulders',
            'image': 'https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500',
            'instructions': [
                'Start in a plank position with hands shoulder-width apart',
                'Lower your body until your chest nearly touches the floor',
                'Keep your core engaged and back straight',
                'Push back up to the starting position',
                'Repeat for desired reps'
            ],
            'tips': [
                'Keep your elbows at a 45-degree angle',
                'Don\'t let your hips sag',
                'Breathe out as you push up',
                'Start with knee push-ups if needed'
            ],
            'video_url': 'https://www.youtube.com/embed/IODxDxX7oi4'
        },
        {
            'name': 'Squats',
            'difficulty': 'beginner',
            'muscle_group': 'Legs, Glutes, Core',
            'image': 'https://images.unsplash.com/photo-1574680096145-d05b474e2155?w=500',
            'instructions': [
                'Stand with feet shoulder-width apart',
                'Lower your body by bending knees and hips',
                'Keep your chest up and back straight',
                'Go down until thighs are parallel to ground',
                'Push through heels to return to start'
            ],
            'tips': [
                'Keep your knees in line with your toes',
                'Don\'t let knees cave inward',
                'Keep weight on your heels',
                'Look straight ahead, not down'
            ],
            'video_url': 'https://www.youtube.com/embed/ultWZbUMPL8'
        },
        {
            'name': 'Plank',
            'difficulty': 'intermediate',
            'muscle_group': 'Core, Shoulders',
            'image': 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=500',
            'instructions': [
                'Start in a forearm plank position',
                'Keep your body in a straight line',
                'Engage your core and glutes',
                'Hold the position without sagging',
                'Breathe steadily throughout'
            ],
            'tips': [
                'Don\'t let your hips drop or rise',
                'Keep your neck neutral',
                'Squeeze your glutes',
                'Start with 20-30 seconds and build up'
            ],
            'video_url': 'https://www.youtube.com/embed/ASdvN_XEl_c'
        },
        {
            'name': 'Burpees',
            'difficulty': 'advanced',
            'muscle_group': 'Full Body',
            'image': 'https://images.unsplash.com/photo-1599058945522-28d584b6f0ff?w=500',
            'instructions': [
                'Start standing, then drop into a squat',
                'Place hands on ground and jump feet back',
                'Perform a push-up',
                'Jump feet back to squat position',
                'Explode up into a jump'
            ],
            'tips': [
                'Land softly to protect your joints',
                'Keep core engaged throughout',
                'Modify by stepping back instead of jumping',
                'Focus on form over speed'
            ],
            'video_url': 'https://www.youtube.com/embed/dZgVxmf6jkA'
        },
        {
            'name': 'Lunges',
            'difficulty': 'beginner',
            'muscle_group': 'Legs, Glutes',
            'image': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=500',
            'instructions': [
                'Stand with feet hip-width apart',
                'Step forward with one leg',
                'Lower your hips until both knees are at 90 degrees',
                'Push back to starting position',
                'Alternate legs'
            ],
            'tips': [
                'Keep your front knee over your ankle',
                'Don\'t let your knee go past your toes',
                'Keep your torso upright',
                'Engage your core for balance'
            ],
            'video_url': 'https://www.youtube.com/embed/QOVaHwm-Q6U'
        },
        {
            'name': 'Pull Ups',
            'difficulty': 'advanced',
            'muscle_group': 'Back, Biceps',
            'image': 'https://images.unsplash.com/photo-1598971639058-211a74a96aea?w=500',
            'instructions': [
                'Hang from a bar with hands shoulder-width apart',
                'Pull yourself up until chin is over the bar',
                'Keep core engaged and avoid swinging',
                'Lower yourself back down with control',
                'Repeat for desired reps'
            ],
            'tips': [
                'Use an overhand grip',
                'Don\'t use momentum to swing',
                'Engage your lats, not just your arms',
                'Use resistance bands for assistance if needed'
            ],
            'video_url': 'https://www.youtube.com/embed/eGo4IYlbE5g'
        }
    ]
    
    # Smart Suggestion Logic
    suggestion = all_exercises[0]
    if current_user.purpose == 'muscle-gain':
        suggestion = {'name': 'Bench Press', 'description': 'Compound movement for chest growth.'}
    elif current_user.purpose == 'weight-loss':
        suggestion = {'name': 'HIIT Circuit', 'description': 'High intensity to burn calories.'}
    elif current_user.purpose == 'flexibility':
        suggestion = {'name': 'Yoga Flow', 'description': 'Improve range of motion.'}
    else:
        suggestion = {'name': 'Daily Walk', 'description': 'Keep moving for general health.'}

    return render_template('exercises.html', user=current_user, exercises=all_exercises, suggestion=suggestion)

    return render_template('exercises.html', user=current_user, exercises=all_exercises, suggestion=suggestion)

@app.route('/exercise/<name>')
@login_required
def exercise_detail(name):
    # Get the same exercise data
    all_exercises = [
        {
            'name': 'Push Ups',
            'difficulty': 'beginner',
            'muscle_group': 'Chest, Triceps, Shoulders',
            'image': 'https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500',
            'instructions': [
                'Start in a plank position with hands shoulder-width apart',
                'Lower your body until your chest nearly touches the floor',
                'Keep your core engaged and back straight',
                'Push back up to the starting position',
                'Repeat for desired reps'
            ],
            'tips': [
                'Keep your elbows at a 45-degree angle',
                'Don\'t let your hips sag',
                'Breathe out as you push up',
                'Start with knee push-ups if needed'
            ],
            'video_url': 'https://www.youtube.com/embed/IODxDxX7oi4'
        },
        {
            'name': 'Squats',
            'difficulty': 'beginner',
            'muscle_group': 'Legs, Glutes, Core',
            'image': 'https://images.unsplash.com/photo-1574680096145-d05b474e2155?w=500',
            'instructions': [
                'Stand with feet shoulder-width apart',
                'Lower your body by bending knees and hips',
                'Keep your chest up and back straight',
                'Go down until thighs are parallel to ground',
                'Push through heels to return to start'
            ],
            'tips': [
                'Keep your knees in line with your toes',
                'Don\'t let knees cave inward',
                'Keep weight on your heels',
                'Look straight ahead, not down'
            ],
            'video_url': 'https://www.youtube.com/embed/ultWZbUMPL8'
        },
        {
            'name': 'Plank',
            'difficulty': 'intermediate',
            'muscle_group': 'Core, Shoulders',
            'image': 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=500',
            'instructions': [
                'Start in a forearm plank position',
                'Keep your body in a straight line',
                'Engage your core and glutes',
                'Hold the position without sagging',
                'Breathe steadily throughout'
            ],
            'tips': [
                'Don\'t let your hips drop or rise',
                'Keep your neck neutral',
                'Squeeze your glutes',
                'Start with 20-30 seconds and build up'
            ],
            'video_url': 'https://www.youtube.com/embed/ASdvN_XEl_c'
        },
        {
            'name': 'Burpees',
            'difficulty': 'advanced',
            'muscle_group': 'Full Body',
            'image': 'https://images.unsplash.com/photo-1599058945522-28d584b6f0ff?w=500',
            'instructions': [
                'Start standing, then drop into a squat',
                'Place hands on ground and jump feet back',
                'Perform a push-up',
                'Jump feet back to squat position',
                'Explode up into a jump'
            ],
            'tips': [
                'Land softly to protect your joints',
                'Keep core engaged throughout',
                'Modify by stepping back instead of jumping',
                'Focus on form over speed'
            ],
            'video_url': 'https://www.youtube.com/embed/dZgVxmf6jkA'
        },
        {
            'name': 'Lunges',
            'difficulty': 'beginner',
            'muscle_group': 'Legs, Glutes',
            'image': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=500',
            'instructions': [
                'Stand with feet hip-width apart',
                'Step forward with one leg',
                'Lower your hips until both knees are at 90 degrees',
                'Push back to starting position',
                'Alternate legs'
            ],
            'tips': [
                'Keep your front knee over your ankle',
                'Don\'t let your knee go past your toes',
                'Keep your torso upright',
                'Engage your core for balance'
            ],
            'video_url': 'https://www.youtube.com/embed/QOVaHwm-Q6U'
        },
        {
            'name': 'Pull Ups',
            'difficulty': 'advanced',
            'muscle_group': 'Back, Biceps',
            'image': 'https://images.unsplash.com/photo-1598971639058-211a74a96aea?w=500',
            'instructions': [
                'Hang from a bar with hands shoulder-width apart',
                'Pull yourself up until chin is over the bar',
                'Keep core engaged and avoid swinging',
                'Lower yourself back down with control',
                'Repeat for desired reps'
            ],
            'tips': [
                'Use an overhand grip',
                'Don\'t use momentum to swing',
                'Engage your lats, not just your arms',
                'Use resistance bands for assistance if needed'
            ],
            'video_url': 'https://www.youtube.com/embed/eGo4IYlbE5g'
        }
    ]
    
    # Find the exercise by name
    exercise = next((ex for ex in all_exercises if ex['name'] == name), None)
    
    if not exercise:
        flash('Exercise not found', 'error')
        return redirect(url_for('exercises'))
    
    return render_template('exercise_detail.html', user=current_user, exercise=exercise)

    return render_template('exercise_detail.html', user=current_user, exercise=exercise)

@app.route('/workout/start')
@login_required
def workout_start():
    """
    Start a workout session
    """
    return render_template('workout_session.html', user=current_user)

@app.route('/workout/complete', methods=['POST'])
@login_required
def workout_complete():
    """
    Complete workout and save data
    """
    data = request.get_json()
    
    # Create workout entry
    workout = Workout(
        user_id=current_user.id,
        workout_type='Strength Training',
        duration=data.get('duration', 0),
        notes=f"Completed {len(data.get('sets', []))} sets"
    )
    db.session.add(workout)
    
    # Increment streak
    current_user.streak_count += 1
    
    db.session.commit()
    return jsonify({'success': True})

    db.session.commit()
    return jsonify({'success': True})





@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/manifest.json')
def manifest():
    """
    PWA Manifest configuration
    Progressive Web App manifest specification adapted from:
    MDN Web Docs (2024). Web app manifests.
    https://developer.mozilla.org/en-US/docs/Web/Manifest
    """
    return jsonify({
        "name": "GargFit - Fitness Tracker",
        "short_name": "GargFit",
        "description": "Your personal fitness companion for tracking workouts, nutrition, and goals",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "portrait-primary",
        "background_color": "#1a1a2e",
        "theme_color": "#4a90e2",
        "icons": [
            {
                "src": "/static/images/icons/icon-192x192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any maskable"
            },
            {
                "src": "/static/images/icons/icon-512x512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "any maskable"
            }
        ],
        "categories": ["health", "fitness", "lifestyle"],
        "screenshots": []
    })

# -----------------------
# Run app
# -----------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create tables inside app context
    app.run(debug=True, port=5001)