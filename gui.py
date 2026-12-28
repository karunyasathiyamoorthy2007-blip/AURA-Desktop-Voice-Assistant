import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import threading
import datetime
import webbrowser
import urllib.parse
import os
import shutil
import subprocess

# ---------------- COLORS ----------------

BG = "#F4F6FC"
WHITE = "#FFFFFF"
PURPLE = "#7357E8"
LIGHT_PURPLE = "#EEEAFE"
DARK = "#25243A"
GREY = "#85869A"
GREEN = "#20B981"
BORDER = "#E7E8F1"

# ---------------- VOICE ENGINE ----------------

engine = pyttsx3.init()
engine.setProperty("rate", 170)

recognizer = sr.Recognizer()

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("AURA - AI Voice Assistant")
root.geometry("1100x720")
root.minsize(950, 650)
root.configure(bg=BG)

is_listening = False

# ---------------- CHAT FUNCTIONS ----------------

def add_message(sender, message):
    conversation.config(state="normal")

    if sender == "You":
        conversation.insert(tk.END, "YOU\n", "user")
    else:
        conversation.insert(tk.END, "AURA\n", "assistant")

    conversation.insert(tk.END, message + "\n\n", "message")

    conversation.config(state="disabled")
    conversation.see(tk.END)

def clear_conversation():
    conversation.config(state="normal")
    conversation.delete("1.0", tk.END)
    conversation.config(state="disabled")

    add_message("AURA", "Conversation cleared. How can I help you?")


def speak(text):
    add_message("AURA", text)
    engine.say(text)
    engine.runAndWait()


# ---------------- DESKTOP AUTOMATION HELPERS ----------------

def open_folder(folder_name):
    """Open a standard Windows user folder."""
    folders = {
        "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
        "documents": os.path.join(os.path.expanduser("~"), "Documents"),
        "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
        "pictures": os.path.join(os.path.expanduser("~"), "Pictures"),
        "music": os.path.join(os.path.expanduser("~"), "Music"),
        "videos": os.path.join(os.path.expanduser("~"), "Videos")
    }

    folder_path = folders.get(folder_name)

    if folder_path and os.path.isdir(folder_path):
        os.startfile(folder_path)
        speak("Opening " + folder_name)
    else:
        speak("I could not find the " + folder_name + " folder.")


def open_windows_settings():
    """Open the main Windows Settings application."""
    try:
        os.startfile("ms-settings:")
        speak("Opening Windows Settings")
    except Exception:
        speak("I could not open Windows Settings.")


def open_file_explorer():
    """Open Windows File Explorer."""
    try:
        os.startfile("explorer.exe")
        speak("Opening File Explorer")
    except Exception:
        speak("I could not open File Explorer.")


def open_application(app_name):
    """Open a supported Windows application."""
    app_paths = {
        "chrome": [
            shutil.which("chrome"),
            os.path.join(os.environ.get("PROGRAMFILES", ""), "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", ""), "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Google", "Chrome", "Application", "chrome.exe")
        ],
        "vscode": [
            shutil.which("code"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Microsoft VS Code", "Code.exe"),
            os.path.join(os.environ.get("PROGRAMFILES", ""), "Microsoft VS Code", "Code.exe")
        ]
    }

    try:
        if app_name == "notepad":
            subprocess.Popen(["notepad.exe"])
        elif app_name == "calculator":
            subprocess.Popen(["calc.exe"])
        else:
            app_path = next(
                (path for path in app_paths.get(app_name, [])
                 if path and os.path.isfile(path)),
                None
            )

            if app_path:
                subprocess.Popen([app_path])
            else:
                speak("I could not find " + app_name + " on this computer.")
                return

        speak("Opening " + app_name)
    except Exception:
        speak("I could not open " + app_name + ".")




# ---------------- COMMAND PROCESSING ----------------

def process_command(command):
    command = command.lower().strip()

    if not command:
        return

    add_message("You", command)

    if "hello" in command or command == "hi":
        speak("Hello! How can I help you today?")

    elif "how are you" in command:
        speak("I am doing great. Thank you for asking!")

    elif "your name" in command:
        speak("My name is Aura. I am your desktop voice assistant.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif command.startswith("search"):
        query = command.replace("search", "", 1).strip()

        if query:
            webbrowser.open(
                "https://www.google.com/search?q="
                + urllib.parse.quote(query)
            )
            speak("Searching for " + query)
        else:
            speak("Please tell me what you want to search.")

    elif "notepad" in command:
        open_application("notepad")

    elif "calculator" in command:
        open_application("calculator")

    elif "chrome" in command or "google chrome" in command:
        open_application("chrome")

    elif "visual studio code" in command or "vs code" in command or "vscode" in command:
        open_application("vscode")

    elif "weather" in command:
        webbrowser.open(
            "https://www.google.com/search?q=weather+today"
        )
        speak("Here is the weather information")

    elif "wikipedia" in command:
        query = command.replace("wikipedia", "", 1).strip()

        if query:
            webbrowser.open(
                "https://en.wikipedia.org/wiki/Special:Search?search="
                + urllib.parse.quote(query)
            )
            speak("Searching Wikipedia for " + query)
        else:
            speak("Please tell me what to search on Wikipedia.")

    elif "open downloads" in command or "downloads folder" in command:
        open_folder("downloads")

    elif "open documents" in command or "documents folder" in command:
        open_folder("documents")

    elif "open desktop" in command or "desktop folder" in command:
        open_folder("desktop")

    elif "open pictures" in command or "pictures folder" in command:
        open_folder("pictures")

    elif "open music folder" in command:
        open_folder("music")

    elif "open videos" in command or "videos folder" in command:
        open_folder("videos")

    elif "open file explorer" in command or "open explorer" in command:
        open_file_explorer()

    elif "open settings" in command or "windows settings" in command:
        open_windows_settings()

    elif "exit" in command or "stop" in command:
        speak("Goodbye! Have a nice day.")
        root.after(1000, root.destroy)

    else:
        speak("Sorry, I don't understand that command.")


# ---------------- TEXT INPUT ----------------

def send_text_command():
    command = command_entry.get().strip()

    if not command:
        return

    command_entry.delete(0, tk.END)
    process_command(command)


def enter_key(event):
    send_text_command()
    return "break"


# ---------------- ORB ANIMATION ----------------

def animate_orb():
    if is_listening:
        orb_outer.itemconfig(2, fill=GREEN)
        root.after(500, reset_orb_animation)


def reset_orb_animation():
    if is_listening:
        orb_outer.itemconfig(2, fill="#9B86F5")
        root.after(500, animate_orb)
    else:
        orb_outer.itemconfig(2, fill=PURPLE)


# ---------------- MICROPHONE ----------------

def listen():
    global is_listening

    if is_listening:
        return

    is_listening = True

    status_label.config(text="● Listening...", fg=GREEN)
    listen_button.config(text="Listening...")
    orb_title.config(text="I'm listening...")

    animate_orb()

    threading.Thread(
        target=listen_thread,
        daemon=True
    ).start()


def listen_thread():
    global is_listening

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=7
            )

        command = recognizer.recognize_google(audio)

        root.after(
            0,
            lambda: process_command(command)
        )

    except sr.WaitTimeoutError:
        root.after(
            0,
            lambda: speak("I did not hear anything. Please try again.")
        )

    except sr.UnknownValueError:
        root.after(
            0,
            lambda: speak("Sorry, I could not understand your voice.")
        )

    except sr.RequestError:
        root.after(
            0,
            lambda: speak("Speech recognition service is unavailable.")
        )

    except Exception:
        root.after(
            0,
            lambda: speak("Microphone error. Please check your microphone.")
        )

    finally:
        is_listening = False
        root.after(0, reset_listen_button)


def reset_listen_button():
    status_label.config(
        text="● Ready to assist",
        fg=GREEN
    )

    listen_button.config(
        text="🎙  Start Listening"
    )

    orb_title.config(
        text="Hello! I'm AURA"
    )

    orb_outer.itemconfig(2, fill=PURPLE)


# ---------------- QUICK ACTIONS ----------------

def quick_command(command):
    process_command(command)


# ---------------- HEADER ----------------

header = tk.Frame(
    root,
    bg=WHITE,
    height=75
)

header.pack(fill="x")
header.pack_propagate(False)

logo = tk.Label(
    header,
    text="✦  AURA",
    font=("Segoe UI", 22, "bold"),
    bg=WHITE,
    fg=PURPLE
)

logo.pack(side="left", padx=30)

header_right = tk.Frame(
    header,
    bg=WHITE
)

header_right.pack(side="right", padx=30)


# ---------------- ABOUT AURA WINDOW ----------------

def show_about():
    about_window = tk.Toplevel(root)
    about_window.title("About AURA")
    about_window.geometry("520x520")
    about_window.resizable(False, False)
    about_window.configure(bg=BG)
    about_window.transient(root)

    # Center the About window on the main application
    about_window.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() - about_window.winfo_width()) // 2
    y = root.winfo_y() + (root.winfo_height() - about_window.winfo_height()) // 2
    about_window.geometry(f"+{x}+{y}")

    top = tk.Frame(about_window, bg=PURPLE, height=125)
    top.pack(fill="x")
    top.pack_propagate(False)

    tk.Label(
        top,
        text="✦  AURA",
        font=("Segoe UI", 28, "bold"),
        bg=PURPLE,
        fg=WHITE
    ).pack(pady=(22, 4))

    tk.Label(
        top,
        text="Your Smart Desktop Voice Assistant",
        font=("Segoe UI", 11),
        bg=PURPLE,
        fg=WHITE
    ).pack()

    content = tk.Frame(about_window, bg=WHITE)
    content.pack(fill="both", expand=True, padx=20, pady=18)

    sections = [
        ("About the Project",
         "AURA is a desktop voice assistant designed to understand voice "
         "and text commands and help users perform common computer tasks."),
        ("Main Features",
         "• Voice command recognition\n"
         "• Text command input\n"
         "• Spoken responses\n"
         "• Open Google and YouTube\n"
         "• Search Google and Wikipedia\n"
         "• Open Notepad and Calculator\n"
         "• Display current date and time\n"
         "• Conversation history and quick actions"),
        ("Technologies Used",
         "Python • Tkinter • SpeechRecognition • PyAudio • pyttsx3"),
        ("Project Purpose",
         "To make everyday desktop tasks easier through a simple, "
         "user-friendly voice and text interface.")
    ]

    for heading, description in sections:
        tk.Label(
            content,
            text=heading,
            font=("Segoe UI", 11, "bold"),
            bg=WHITE,
            fg=PURPLE,
            anchor="w"
        ).pack(fill="x", pady=(7, 3))

        tk.Label(
            content,
            text=description,
            font=("Segoe UI", 9),
            bg=WHITE,
            fg=DARK,
            justify="left",
            anchor="w",
            wraplength=445
        ).pack(fill="x")

    tk.Button(
        content,
        text="Close",
        font=("Segoe UI", 10, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground="#6044D2",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=24,
        pady=8,
        command=about_window.destroy
    ).pack(pady=(17, 3))





# ---------------- WINDOW CONTROLS ----------------

# Custom Exit and Minimize buttons removed.

about_button = tk.Button(
    header_right,
    text="About",
    font=("Segoe UI", 9, "bold"),
    bg=LIGHT_PURPLE,
    fg=PURPLE,
    activebackground="#DDD5FF",
    relief="flat",
    cursor="hand2",
    padx=12,
    pady=6,
    command=show_about
)

about_button.pack(side="right", padx=8)

clock_label = tk.Label(
    header_right,
    text="",
    font=("Segoe UI", 10, "bold"),
    fg=DARK,
    bg=WHITE
)

clock_label.pack(side="right", padx=(15, 0))

status_label = tk.Label(
    header_right,
    text="● Ready to assist",
    font=("Segoe UI", 10, "bold"),
    fg=GREEN,
    bg=WHITE
)

status_label.pack(side="right")


# ---------------- LIVE CLOCK ----------------

def update_clock():
    now = datetime.datetime.now()

    clock_label.config(
        text=now.strftime("%d %b %Y  |  %I:%M:%S %p")
    )

    root.after(1000, update_clock)


update_clock()


# ---------------- MAIN CONTAINER ----------------

main = tk.Frame(root, bg=BG)

main.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


# ---------------- LEFT SECTION ----------------

left = tk.Frame(main, bg=BG)

left.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 15)
)

welcome = tk.Label(
    left,
    text="Your AI Assistant",
    font=("Segoe UI", 25, "bold"),
    bg=BG,
    fg=DARK
)

welcome.pack(anchor="w", pady=(5, 5))

subtitle = tk.Label(
    left,
    text="Speak naturally. Let AURA help you.",
    font=("Segoe UI", 11),
    bg=BG,
    fg=GREY
)

subtitle.pack(anchor="w", pady=(0, 20))


# ---------------- AI ASSISTANT CARD ----------------

assistant_card = tk.Frame(
    left,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)

assistant_card.pack(fill="x", pady=(0, 18))

orb_area = tk.Frame(
    assistant_card,
    bg=WHITE,
    height=210
)

orb_area.pack(fill="x")
orb_area.pack_propagate(False)

orb_outer = tk.Canvas(
    orb_area,
    width=150,
    height=150,
    bg=WHITE,
    highlightthickness=0
)

orb_outer.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

orb_outer.create_oval(
    8, 8, 142, 142,
    fill=LIGHT_PURPLE,
    outline=""
)

orb_outer.create_oval(
    22, 22, 128, 128,
    fill=PURPLE,
    outline=""
)

orb_outer.create_text(
    75, 75,
    text="✦",
    fill=WHITE,
    font=("Segoe UI", 42, "bold")
)

orb_title = tk.Label(
    assistant_card,
    text="Hello! I'm AURA",
    font=("Segoe UI", 18, "bold"),
    bg=WHITE,
    fg=DARK
)

orb_title.pack(pady=(0, 5))

orb_subtitle = tk.Label(
    assistant_card,
    text="Your personal desktop voice assistant",
    font=("Segoe UI", 10),
    bg=WHITE,
    fg=GREY
)

orb_subtitle.pack(pady=(0, 18))

listen_button = tk.Button(
    assistant_card,
    text="🎙  Start Listening",
    font=("Segoe UI", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#6044D2",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=25,
    pady=12,
    command=listen
)

listen_button.pack(pady=(0, 22))


# ---------------- QUICK ACTIONS ----------------

quick_title = tk.Label(
    left,
    text="Quick Actions",
    font=("Segoe UI", 15, "bold"),
    bg=BG,
    fg=DARK
)

quick_title.pack(anchor="w", pady=(5, 12))

quick_frame = tk.Frame(left, bg=BG)

quick_frame.pack(fill="x")

actions = [
    ("🌐  Google", "open google"),
    ("▶  YouTube", "open youtube"),
    ("🧮  Calculator", "calculator"),
    ("📝  Notepad", "notepad")
]

for label, command in actions:

    button = tk.Button(
        quick_frame,
        text=label,
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg=DARK,
        activebackground=LIGHT_PURPLE,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=12,
        command=lambda c=command: quick_command(c)
    )

    button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=4
    )


# ---------------- RIGHT SECTION ----------------

right = tk.Frame(
    main,
    bg=WHITE,
    width=340,
    highlightbackground=BORDER,
    highlightthickness=1
)

right.pack(side="right", fill="both")
right.pack_propagate(False)

chat_heading = tk.Label(
    right,
    text="Conversation",
    font=("Segoe UI", 18, "bold"),
    bg=WHITE,
    fg=DARK
)

chat_heading.pack(
    anchor="w",
    padx=20,
    pady=(22, 5)
)

chat_subtitle = tk.Label(
    right,
    text="Your recent interactions",
    font=("Segoe UI", 10),
    bg=WHITE,
    fg=GREY
)

chat_subtitle.pack(
    anchor="w",
    padx=20,
    pady=(0, 12)
)

clear_button = tk.Button(
    right,
    text="🗑 Clear Conversation",
    font=("Segoe UI", 9, "bold"),
    bg=LIGHT_PURPLE,
    fg=PURPLE,
    activebackground="#DDD5FF",
    relief="flat",
    cursor="hand2",
    command=clear_conversation
)

clear_button.pack(
    anchor="e",
    padx=18,
    pady=(0, 10)
)

# ---------------- CONVERSATION AREA ----------------

conversation = scrolledtext.ScrolledText(
    right,
    font=("Segoe UI", 10),
    bg="#FAFAFE",
    fg=DARK,
    relief="flat",
    wrap=tk.WORD,
    padx=12,
    pady=12,
    state="disabled"
)

conversation.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=(0, 12)
)

conversation.tag_config(
    "user",
    foreground=PURPLE,
    font=("Segoe UI", 10, "bold")
)

conversation.tag_config(
    "assistant",
    foreground=GREEN,
    font=("Segoe UI", 10, "bold")
)

conversation.tag_config(
    "message",
    foreground=DARK,
    font=("Segoe UI", 10)
)


# ---------------- TEXT COMMAND BOX ----------------

input_frame = tk.Frame(
    right,
    bg=WHITE
)

input_frame.pack(
    fill="x",
    padx=15,
    pady=(0, 15)
)

command_entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 10),
    bg="#F5F5FC",
    fg=DARK,
    relief="flat",
    insertbackground=PURPLE
)

command_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 8)
)

command_entry.insert(0, "Type your command...")

def clear_placeholder(event):
    if command_entry.get() == "Type your command...":
        command_entry.delete(0, tk.END)

command_entry.bind("<FocusIn>", clear_placeholder)
command_entry.bind("<Return>", enter_key)

send_button = tk.Button(
    input_frame,
    text="Send ➤",
    font=("Segoe UI", 10, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#6044D2",
    relief="flat",
    cursor="hand2",
    padx=14,
    pady=9,
    command=send_text_command
)

send_button.pack(side="right")


# ---------------- COMMANDS CARD ----------------

commands_card = tk.Frame(right, bg=WHITE)

commands_card.pack(
    fill="x",
    padx=18,
    pady=(0, 15)
)

commands_title = tk.Label(
    commands_card,
    text="Try saying",
    font=("Segoe UI", 12, "bold"),
    bg=WHITE,
    fg=DARK
)

commands_title.pack(anchor="w", pady=(0, 8))

commands_text = [
    "Hello",
    "What is the time?",
    "Open Google",
    "Search Python tutorials",
    "Open Wikipedia Python",
    "Open Downloads",
    "Open Documents",
    "Open File Explorer",
    "Open Settings",
    "Open Chrome",
    "Open VS Code"
]

for item in commands_text:

    tk.Label(
        commands_card,
        text="•  " + item,
        font=("Segoe UI", 9),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w", pady=2)


# ---------------- FOOTER ----------------

footer = tk.Label(
    root,
    text="AURA  •  Your smart desktop companion",
    font=("Segoe UI", 9),
    bg=BG,
    fg=GREY
)

footer.pack(pady=(0, 10))


# ---------------- START APPLICATION ----------------

add_message(
    "AURA",
    "Hello! I am ready to assist you."
)

root.mainloop()

