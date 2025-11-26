# GargFit - Fitness Tracker PWA 💪

A modern Progressive Web App for tracking fitness goals, workouts, nutrition, and progress. Built with Python Flask backend and vanilla JavaScript frontend, installable on any device.

## ✨ Features

### Core Functionality
- 🔐 **User Authentication** - Secure login/register with password hashing
- 📊 **Dashboard** - Visual analytics with Chart.js integration
- 🏋️ **Workout Tracking** - Log exercises with interactive workout sessions
- 🥗 **Nutrition Tracking** - Monitor calories, protein, carbs, and fats
- 🎯 **Goal Setting** - Set and track fitness goals
- 📚 **Exercise Library** - Detailed instructions and video guides

### PWA Features
- 📱 **Install to Home Screen** - Works like a native app on iOS and Android
- 🔌 **Offline Support** - Access your data even without internet
- ⚡ **Fast Loading** - Service worker caching for instant load times
- 🎨 **Responsive Design** - Optimized for mobile, tablet, and desktop
- 🌓 **Dark/Light Mode** - Toggle between themes

### User Experience
- ✨ **Modern UI** - Smooth animations and transitions
- 🎯 **Smart Suggestions** - Personalized exercise recommendations
- 💬 **Motivational Quotes** - Daily inspiration on your dashboard
- 📈 **Progress Visualization** - Charts and graphs for tracking progress

## 🚀 Quick Start (Local Development)

### Prerequisites
- Python 3.11+
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the app**
   - Open your browser and go to `http://localhost:5001`
   - Register a new account to get started

## 📱 Installing as a Mobile App

### On iPhone/iPad (iOS)
1. Open the app in Safari
2. Tap the Share button (square with arrow)
3. Scroll down and tap "Add to Home Screen"
4. Tap "Add" - the app icon will appear on your home screen

### On Android
1. Open the app in Chrome
2. Tap the menu (three dots)
3. Tap "Install app" or "Add to Home Screen"
4. Confirm installation

### On Desktop (Chrome/Edge)
1. Look for the install icon in the address bar
2. Click to install as a desktop app
3. The app will open in its own window

## 🌐 Deployment

Want to share your fitness tracker with others? See [DEPLOYMENT.md](DEPLOYMENT.md) for step-by-step instructions on deploying to Render (free tier available).

Once deployed, you'll get:
- A shareable URL (e.g., `https://your-app.onrender.com`)
- Automatic HTTPS
- PostgreSQL database
- Anyone can access and install your app

## 📁 Project Structure

```
fitness-tracker/
├── app.py                 # Main Flask application
├── models.py             # Database models (User, Workout, Meal, etc.)
├── recommendations.py    # Fitness recommendations logic
├── requirements.txt      # Python dependencies
├── Procfile             # Deployment configuration
├── runtime.txt          # Python version for deployment
├── templates/           # HTML templates
│   ├── base.html       # Base template with PWA setup
│   ├── dashboard.html  # Main dashboard
│   ├── exercises.html  # Exercise library
│   └── ...
├── static/
│   ├── css/
│   │   └── style.css   # Main stylesheet
│   ├── js/
│   │   ├── main.js     # Main JavaScript
│   │   ├── pwa.js      # PWA installation logic
│   │   └── service-worker.js  # Offline caching
│   └── images/
│       └── icons/      # PWA icons
└── DEPLOYMENT.md       # Deployment guide
```

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Charts**: Chart.js
- **Authentication**: Flask-Login
- **PWA**: Service Workers, Web App Manifest
- **Deployment**: Render, Gunicorn

## 🔒 Security Notes

- All passwords are hashed using Werkzeug's security utilities
- Secret keys should be changed in production (use environment variables)
- HTTPS is required for PWA features (automatically provided by Render)

## 📝 Development Notes

- The app uses SQLite for local development
- Production deployment uses PostgreSQL
- Service worker caches static assets for offline use
- Theme preference is stored in localStorage

## 🤝 Contributing

This is a personal project, but feel free to fork and customize for your own use!

## 📄 License

This project is for educational purposes.

## 🙏 Acknowledgments

- Flask framework and documentation
- Chart.js for data visualization
- Font Awesome for icons
- Unsplash for exercise images
