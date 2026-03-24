# My Cinematic Photo Album

A personal photo album web application built with Django, featuring cinematic animations and background music.

## Features

- 🔐 User authentication (login required)
- 🎬 Cinematic photo slideshow with 10 photos
- 🎵 Background music selection (2 songs included)
- 🎮 Interactive controls (pause, volume, navigation)
- 🎭 Movie-like ending screen
- 📱 Responsive design

## Setup Instructions

1. **Install Dependencies** (if needed):
   ```bash
   pip install django
   ```

2. **Run Database Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser** (for login):
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create a username and password.

4. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**:
   - Open your browser and go to: `http://127.0.0.1:8000/`
   - Login with the superuser credentials you created
   - Click "Start Album" to begin the cinematic experience

## Controls

- **Mouse**: Left click to advance slides, right click to go back
- **Keyboard**: Space to pause/resume, Arrow keys for navigation
- **Music**: Select from dropdown and adjust volume slider
- **Pause**: Click pause button to stop the slideshow and music

## Customization

- **Photos**: Replace files in `myapp/static/myapp/images/` (pic1.jpg to pic10.jpg)
- **Music**: Replace files in `myapp/static/myapp/music/` (song1.mp3, song2.mp3)
- **Text**: Edit the text in each slide in `myapp/templates/myapp/index.html`

## File Structure

```
myproject/
├── myapp/
│   ├── static/myapp/
│   │   ├── images/          # Photo files
│   │   └── music/           # Music files
│   └── templates/myapp/
│       └── index.html       # Main album template
├── myproject/
│   ├── settings.py
│   └── urls.py
└── manage.py
```