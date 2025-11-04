Chit-Chat Bot (Flask Web App)

Description:
Chit-Chat Bot is a Python Flask web application that provides a responsive, smartphone-style chat interface with predefined chatbot responses. The interface has a clean black/grey theme and works on desktop and mobile devices.

Features
Real-time chat interaction
Mobile-friendly, responsive design
Smartphone-style chat interface
Simple predefined chatbot logic

Folder Structure
Chit-Chat-Flask/
│
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # HTML interface
└── static/
    ├── style.css          # CSS styling
    └── script.js          # JS functionality

How It Works
User types a message in the chat input box.
The message is sent to the Flask backend via AJAX.
The backend processes the message and returns a reply.
Chat interface dynamically displays the conversation.

Setup & Run
Clone the repository:
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

(Optional) Create a virtual environment:
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # macOS/Linux

Install dependencies:
pip install -r requirements.txt

Run the app:
python app.py

Open your browser:
http://127.0.0.1:5000

Deployment Options
Replit: Easiest way to get a live URL.

Railway / Render: Free Python hosting for web apps.

Dependencies
Flask
