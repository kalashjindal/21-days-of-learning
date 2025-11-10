# Quick Start Guide

## Running the Fitness App

1. **Navigate to the project directory:**
```bash
cd fitness-app
```

2. **Start the Flask server:**
```bash
python3 app.py
```

3. **Access the application:**
Open your browser and go to: `http://localhost:5000`

## Using the App

### Step 1: Fill Out Your Profile
- Enter your name, age, gender, weight, and height
- Select your fitness level (Beginner/Intermediate/Advanced)
- Choose your primary fitness goal
- List available equipment (comma-separated)
- Optionally add any medical limitations

### Step 2: Get Your Workout Plan
- Click "Get My Workout Plan"
- View personalized exercise recommendations
- Exercises are grouped by muscle category
- Each exercise shows difficulty, equipment needed, and rep ranges

### Step 3: View Registered Users
- Click "View All Users" to see all registered profiles
- Data is stored in `data/users.csv`

## Example User Data

```
Name: John Smith
Age: 28
Gender: Male
Weight: 75 kg
Height: 178 cm
Fitness Level: Intermediate
Goal: Muscle Gain
Equipment: Dumbbells, Barbell, Bench, Pull-up Bar
```

## Testing with curl

You can also test the API directly:

```bash
curl -X POST http://127.0.0.1:5000/register \
  -d "name=John Smith" \
  -d "age=28" \
  -d "gender=Male" \
  -d "weight=75" \
  -d "height=178" \
  -d "fitness_level=Intermediate" \
  -d "goal=Muscle Gain" \
  -d "equipment=Dumbbells, Barbell, Bench, Pull-up Bar" \
  -d "limitations="
```

## Troubleshooting

**Port already in use:**
```bash
# Find and kill the process using port 5000
lsof -ti:5000 | xargs kill -9
```

**Dependencies not installed:**
```bash
pip3 install -r requirements.txt
```

**CSV file not found:**
The app automatically creates `data/users.csv` on first run.

## Features Demonstrated

✅ User data collection via web form
✅ CSV data storage with timestamps
✅ Exercise database (35+ exercises)
✅ Smart recommendation algorithm
✅ Responsive web design
✅ Multiple routes and templates
✅ Form validation
✅ Data persistence
