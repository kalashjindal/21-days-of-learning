# Fitness App - Personalized Workout Planner

A Flask-based web application that provides personalized exercise recommendations based on user profiles.

## Features

- **User Registration**: Collect comprehensive user information including:
  - Personal details (name, age, gender, weight, height)
  - Fitness level (Beginner, Intermediate, Advanced)
  - Fitness goals (Weight Loss, Muscle Gain, Endurance, General Fitness)
  - Available equipment
  - Medical conditions/limitations

- **Exercise Database**: 35+ gym exercises across 7 categories:
  - Chest
  - Back
  - Legs
  - Shoulders
  - Arms
  - Core
  - Cardio

- **Smart Recommendations**: Personalized exercise suggestions based on:
  - User's fitness level
  - Fitness goals
  - Available equipment
  - Exercise difficulty matching

- **Data Persistence**: User data saved to CSV file with timestamps

- **User Management**: View all registered users

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
fitness-app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── data/
│   ├── users.csv          # User data storage
│   └── exercises.json     # Exercise database
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Registration form
│   ├── exercises.html     # Exercise recommendations
│   └── users.html         # User list
└── static/
    └── style.css          # Styling
```

## Usage

1. **Register**: Fill out the registration form with your personal information
2. **Get Recommendations**: Submit the form to receive personalized exercise suggestions
3. **View Users**: Click "View All Users" to see registered users

## Exercise Recommendation Logic

The app recommends exercises based on:
- **Fitness Level**: Filters out exercises that are too advanced
- **Goals**: Prioritizes exercise categories aligned with your goal
- **Equipment**: Only suggests exercises you can perform with available equipment
- **Bodyweight**: Always includes bodyweight exercises as a baseline

## Technologies Used

- **Backend**: Python Flask
- **Data Processing**: Pandas
- **Frontend**: HTML, CSS (responsive design)
- **Data Storage**: CSV files, JSON

## API Endpoints

- `GET /` - Home page with registration form
- `POST /register` - Submit user data and get recommendations
- `GET /users` - View all registered users

## Testing

The application has been tested with:
- Form validation
- CSV data storage
- Exercise recommendation algorithm
- Responsive UI design

## Future Enhancements

- User authentication and profiles
- Workout plan tracking
- Progress monitoring
- Exercise videos and images
- Mobile app version
- Database integration (SQLite/PostgreSQL)
