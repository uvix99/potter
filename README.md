# 🎙️ Potter v4.0 Stable

A modular voice-controlled desktop assistant built with **Python** that performs everyday desktop tasks through natural voice commands. Potter is designed with a clean, scalable architecture using a centralized **Command Router**, making it easy to maintain and extend with new features.

---

# ✨ Features

### 🎤 Voice Interaction

* Speech Recognition
* Text-to-Speech
* Natural voice command processing

### 📝 Productivity

* Save notes
* Read the latest note
* Open notes folder
* Create reminders

### 🌦️ Information

* Current weather
* Weather for any city
* Latest news headlines
* Date and time
* Battery status

### 🌐 Web & Browser

* Google Search
* Open websites

### 💻 Desktop Automation

* Open applications
* Close applications
* Open folders
* Take screenshots
* Camera access
* Volume control
* Lock computer
* System commands

### 🏗️ Architecture

* Modular project structure
* Command Router
* Dedicated command handlers
* Centralized logging
* Environment variable support (.env)
* Easy to extend

---

# 🏛️ Architecture

```
                User
                  │
                  ▼
        Speech Recognition
                  │
                  ▼
              main.py
                  │
                  ▼
          Command Router
                  │
     ┌────────────┼────────────┐
     ▼            ▼            ▼
 Notes       System       Reminder
 Handler      Handler       Handler
     ▼            ▼            ▼
       Individual Modules
```

Potter v4 replaces the traditional long `if-elif` command chain with a modular **Command Router**, allowing every feature to be implemented independently while keeping `main.py` clean and easy to maintain.

---

# 📁 Project Structure

```
potter/
│
├── modules/
│   ├── register.py
│   ├── notes_handler.py
│   ├── system_handler.py
│   ├── exit_handler.py
│
├── utils/
│   ├── logger.py
│
├── logs/
├── notes/
├── Screenshots/
│
├── apps.py
├── browser.py
├── camera.py
├── config.py
├── folders.py
├── main.py
├── news.py
├── notes.py
├── reminder.py
├── router.py
├── router_result.py
├── speech.py
├── system.py
├── weather.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── LICENSE
```

---

# ⚙️ Requirements

* Python 3.13+
* Windows 10/11
* Microphone
* Internet connection (for Weather & News)

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/uvix99/potter.git
```

Move into the project

```bash
cd potter
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a file named `.env`

Example:

```env
OPENWEATHER_API_KEY=your_openweather_api_key
NEWS_API_KEY=your_news_api_key
```

Never commit your real API keys.

---

# ▶️ Running Potter

```bash
python main.py
```

---

# 🎙️ Example Voice Commands

| Voice Command            | Action                          |
| ------------------------ | ------------------------------- |
| tell me today's weather  | Get weather for default city    |
| weather in Delhi         | Get weather for a specific city |
| tell me the news         | Read latest headlines           |
| save a note              | Save a new note                 |
| read my last note        | Read the latest saved note      |
| open notes folder        | Open notes directory            |
| remind me                | Create a reminder               |
| open calculator          | Launch Calculator               |
| open chrome              | Launch Chrome                   |
| open youtube             | Open YouTube                    |
| google python decorators | Perform a Google search         |
| take screenshot          | Capture a screenshot            |
| battery status           | Show battery percentage         |
| what is the time         | Tell the current time           |
| lock computer            | Lock the workstation            |
| exit                     | Close Potter                    |

---

# 📦 Technologies Used

* Python 3.13
* SpeechRecognition
* PyAudio
* pyttsx3
* Requests
* OpenWeather API
* News API
* OpenCV
* PyAutoGUI
* psutil
* python-dotenv
* Threading
* Logging

---

# 🪵 Logging

Potter includes centralized logging for easier debugging and monitoring.

The logging system records:

* Application startup
* Router activity
* Command execution
* Weather requests
* News requests
* Notes
* Reminders
* System operations
* Errors and warnings

Logs are automatically stored in the `logs/` directory.

---

# 🛠️ Potter v4 Highlights

* Complete architectural refactor
* Centralized Command Router
* Modular command handlers
* Secure configuration using `.env`
* Improved logging
* Cleaner project structure
* Easier future expansion
* Better maintainability
* Stable voice command execution

---

# 🔮 Future Improvements

* AI conversation support
* Offline speech recognition
* Calendar integration
* Email support
* Music playback controls
* Plugin architecture
* Smart scheduling
* Wake word detection
* AI-powered command understanding
* Cross-platform support

---

# 🤝 Contributing

Contributions, bug reports, and feature suggestions are welcome.

If you'd like to improve Potter:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

See the `LICENSE` file for more information.

---

# 👨‍💻 Author

**Yuvraj**

Automobile Engineering Student
Python Developer
Passionate about AI, automation, and software development.

---

# ⭐ Support

If you found Potter useful, consider giving the repository a ⭐ on GitHub.

Your support helps motivate future development and improvements.

---

## Potter v4.0 Stable

**A modular, extensible, and reliable Python voice assistant built for desktop automation.**


# 🎙️ Supported Voice Commands

The following are examples of voice commands supported by Potter.

## 📝 Notes

| Voice Command     | Action                     |
| ----------------- | -------------------------- |
| save a note       | Save a new note            |
| take a note       | Save a new note            |
| read my last note | Read the latest saved note |
| get latest note   | Read the latest saved note |
| open notes folder | Open the notes directory   |

---

## ⏰ Reminders

| Voice Command  | Action            |
| -------------- | ----------------- |
| remind me      | Create a reminder |
| set a reminder | Create a reminder |

---

## 🌦️ Weather

| Voice Command             | Action                              |
| ------------------------- | ----------------------------------- |
| tell me today's weather   | Show weather for the default city   |
| what is the weather today | Show weather for the default city   |
| weather in Bangalore      | Show weather for Bangalore          |
| weather in Delhi          | Show weather for Delhi              |
| weather in *city*         | Show weather for any supported city |

---

## 📰 News

| Voice Command    | Action                         |
| ---------------- | ------------------------------ |
| tell me the news | Read the latest news headlines |
| latest news      | Read the latest news headlines |
| news             | Read the latest news headlines |

---

## 🌐 Browser

| Voice Command               | Action        |
| --------------------------- | ------------- |
| google Python tutorials     | Search Google |
| search for machine learning | Search Google |
| open youtube                | Open YouTube  |
| open github                 | Open GitHub   |
| open google                 | Open Google   |

---

## 💻 Applications

| Voice Command    | Action             |
| ---------------- | ------------------ |
| open calculator  | Open Calculator    |
| open notepad     | Open Notepad       |
| open chrome      | Open Google Chrome |
| close calculator | Close Calculator   |
| close notepad    | Close Notepad      |

---

## 📁 Folder Operations

| Voice Command  | Action                |
| -------------- | --------------------- |
| open downloads | Open Downloads folder |
| open documents | Open Documents folder |
| open desktop   | Open Desktop folder   |

---

## 📸 Screenshot

| Voice Command      | Action               |
| ------------------ | -------------------- |
| take screenshot    | Capture a screenshot |
| capture screenshot | Capture a screenshot |

---

## 📷 Camera

| Voice Command | Action            |
| ------------- | ----------------- |
| open camera   | Open the camera   |
| start camera  | Launch the camera |

---

## ⚙️ System Commands

| Voice Command        | Action                  |
| -------------------- | ----------------------- |
| battery status       | Show battery percentage |
| what is the time     | Tell the current time   |
| what is today's date | Tell today's date       |
| lock computer        | Lock the workstation    |
| increase volume      | Increase system volume  |
| decrease volume      | Decrease system volume  |
| mute volume          | Mute the system         |

---

## 👋 Exit

| Voice Command | Action       |
| ------------- | ------------ |
| exit          | Close Potter |
| goodbye       | Close Potter |
| quit          | Close Potter |

> **Note:** Potter recognizes natural variations of these commands. The exact phrases supported depend on the command handlers implemented in the current version.
