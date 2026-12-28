# AURA – Desktop Voice Assistant

**AURA** is a personal desktop voice assistant developed using Python. It allows you to interact with your computer through voice commands and text input while automating everyday desktop activities through a simple, interactive graphical interface.

## ✨ Features

### 🎙️ Voice Assistant
- Voice command recognition
- Text-to-speech responses
- Responds to basic greetings
- Provides current date and time

### 🌐 Web Automation
- Open Google and YouTube
- Search Google and Wikipedia
- Search for weather information

### 💻 Desktop Automation
- Open Notepad, Calculator, Google Chrome and Visual Studio Code
- Open File Explorer and Windows Settings
- Access Downloads, Documents, Desktop, Pictures, Music and Videos folders

### 🎨 Graphical User Interface
- Modern desktop interface
- Animated assistant orb
- Live date and time display
- Conversation history
- Text command input
- Quick action buttons
- About section

## 🛠️ Technologies Used

- Python
- Tkinter
- SpeechRecognition
- PyAudio
- pyttsx3
- PyInstaller

## 📁 Project Structure

```text
Desktop-Voice-Assistant/
│
├── gui.py
├── AURA.ico
├── README.md
├── requirements.txt
└── .gitignore
```

## ⚙️ Requirements

- Windows operating system
- Python 3.13 or compatible version
- Microphone for voice commands
- Internet connection for voice recognition and web features

## 🚀 Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd Desktop-Voice-Assistant
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run AURA**

```bash
python gui.py
```

## 📦 Build a Windows Executable

**Install PyInstaller**

```bash
pip install pyinstaller
```

**Build the executable**

```bash
pyinstaller --onefile --windowed --name AURA --icon=AURA.ico gui.py
```

The executable will be available inside the `dist` folder.

## 🔮 Future Improvements

- More desktop automation commands
- Improved voice recognition
- Additional application controls
- More intelligent assistant responses

## 👩‍💻 Developer

Developed independently as a personal project to explore Python, voice recognition, graphical user interfaces and desktop automation.

## 📌 Project Status

**Completed – Personal Desktop Voice Assistant**

---

⭐ If you find this project interesting, consider giving the repository a star!