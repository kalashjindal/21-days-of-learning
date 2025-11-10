from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'fitness_app_secret_key_2024'

# File paths
USERS_CSV = os.path.join('data', 'users.csv')
EXERCISES_JSON = os.path.join('data', 'exercises.json')

# Load exercises from JSON
def load_exercises():
    with open(EXERCISES_JSON, 'r') as f:
        data = json.load(f)
    return data['exercises']

# Initialize CSV file if it doesn't exist
def init_csv():
    if not os.path.exists(USERS_CSV):
        df = pd.DataFrame(columns=[
            'timestamp', 'name', 'age', 'gender', 'weight', 'height',
            'fitness_level', 'goal', 'equipment', 'limitations'
        ])
        df.to_csv(USERS_CSV, index=False)

# Save user data to CSV
def save_user_data(user_data):
    user_data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df = pd.DataFrame([user_data])
    
    if os.path.exists(USERS_CSV):
        df.to_csv(USERS_CSV, mode='a', header=False, index=False)
    else:
        df.to_csv(USERS_CSV, index=False)

# Recommend exercises based on user profile
def recommend_exercises(user_data):
    exercises = load_exercises()
    recommended = []
    
    fitness_level = user_data.get('fitness_level', 'Beginner')
    goal = user_data.get('goal', 'General Fitness')
    equipment_list = user_data.get('equipment', '').split(',')
    equipment_list = [e.strip() for e in equipment_list if e.strip()]
    
    # Add bodyweight to equipment list by default
    if 'Bodyweight' not in equipment_list:
        equipment_list.append('Bodyweight')
    
    # Define exercise priorities based on goals
    goal_categories = {
        'Weight Loss': ['Cardio', 'Legs', 'Core'],
        'Muscle Gain': ['Chest', 'Back', 'Legs', 'Shoulders', 'Arms'],
        'Endurance': ['Cardio', 'Core', 'Legs'],
        'General Fitness': ['Chest', 'Back', 'Legs', 'Shoulders', 'Arms', 'Core', 'Cardio']
    }
    
    priority_categories = goal_categories.get(goal, goal_categories['General Fitness'])
    
    # Filter exercises based on difficulty and equipment
    for exercise in exercises:
        # Check difficulty level
        if fitness_level == 'Beginner' and exercise['difficulty'] == 'Advanced':
            continue
        elif fitness_level == 'Intermediate' and exercise['difficulty'] == 'Advanced':
            # Allow some advanced exercises for intermediate users
            if exercise['category'] not in priority_categories[:2]:
                continue
        
        # Check equipment availability
        has_equipment = any(eq in equipment_list for eq in exercise['equipment'])
        
        if has_equipment and exercise['category'] in priority_categories:
            recommended.append(exercise)
    
    # Sort by priority categories
    def category_priority(exercise):
        try:
            return priority_categories.index(exercise['category'])
        except ValueError:
            return len(priority_categories)
    
    recommended.sort(key=category_priority)
    
    # Group exercises by category
    grouped_exercises = {}
    for exercise in recommended:
        category = exercise['category']
        if category not in grouped_exercises:
            grouped_exercises[category] = []
        grouped_exercises[category].append(exercise)
    
    return grouped_exercises

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    try:
        user_data = {
            'name': request.form.get('name'),
            'age': request.form.get('age'),
            'gender': request.form.get('gender'),
            'weight': request.form.get('weight'),
            'height': request.form.get('height'),
            'fitness_level': request.form.get('fitness_level'),
            'goal': request.form.get('goal'),
            'equipment': request.form.get('equipment'),
            'limitations': request.form.get('limitations', '')
        }
        
        # Save user data
        save_user_data(user_data)
        
        # Get exercise recommendations
        exercises = recommend_exercises(user_data)
        
        return render_template('exercises.html', 
                             user_name=user_data['name'],
                             exercises=exercises,
                             user_data=user_data)
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/users')
def view_users():
    try:
        if os.path.exists(USERS_CSV):
            df = pd.read_csv(USERS_CSV)
            users = df.to_dict('records')
            return render_template('users.html', users=users)
        else:
            return render_template('users.html', users=[])
    except Exception as e:
        flash(f'Error loading users: {str(e)}', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    init_csv()
    app.run(debug=True, host='0.0.0.0', port=5000)
