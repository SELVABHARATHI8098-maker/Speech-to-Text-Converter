
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
import speech_recognition as sr
import os

# Main Window
root = tk.Tk()
root.title("Speech-to-Text Converter")
root.geometry("800x700")
root.configure(bg="#F0F6FF")

# Global Variables
audio_file = ""
recognizer = sr.Recognizer()

language_var = tk.StringVar(value="English")

languages = {
    "English": "en-US",
    "Tamil": "ta-IN"
}


# Update Status
def update_status(message):
    root.after(0, lambda: status_label.config(text=message))


# Upload Audio
def upload_audio():
    global audio_file

    audio_file = filedialog.askopenfilename(
        filetypes=[("WAV Audio", "*.wav")]
    )

    if audio_file:
        file_label.config(text=os.path.basename(audio_file))


# Microphone Recording
def record_audio():
    print("Microphone button clicked!")

    status_label.config(text="Starting microphone...")

    threading.Thread(
        target=record_audio_worker,
        daemon=True
    ).start()


def record_audio_worker():
    try:
        print("Opening microphone...")

        with sr.Microphone() as source:
            print("Microphone detected!")

            root.after(
                0,
                lambda: status_label.config(
                    text="Listening... Speak now!"
                )
            )

            recognizer.adjust_for_ambient_noise(
                source, duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=15
            )

        print("Recording completed!")

        root.after(
            0,
            lambda: status_label.config(
                text="Converting speech..."
            )
        )

        selected_language = languages[language_var.get()]

        text = recognizer.recognize_google(
            audio,
            language=selected_language
        )

        def show_result():
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, text)
            status_label.config(
                text="Conversion successful!"
            )

        root.after(0, show_result)

    except Exception as e:
        print("MICROPHONE ERROR:", repr(e))

        error_message = str(e)

        root.after(
            0,
            lambda msg=error_message: status_label.config(
                text="Error: " + msg
            )
        )


# Convert Uploaded Audio
def convert_audio():

    if not audio_file:
        messagebox.showwarning(
            "Warning",
            "Please upload an audio file!"
        )
        return

    try:
        status_label.config(text="Processing audio...")
        root.update_idletasks()

        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        selected_language = languages[language_var.get()]

        text = recognizer.recognize_google(
            audio,
            language=selected_language
        )

        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)

        status_label.config(
            text="Conversion Successful!"
        )

    except sr.UnknownValueError:
        messagebox.showerror(
            "Error",
            "Could not understand audio."
        )

    except sr.RequestError:
        messagebox.showerror(
            "Error",
            "Internet connection problem."
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Save Text
def save_text():

    text = text_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning(
            "Warning",
            "No text to save!"
        )
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text)

        messagebox.showinfo(
            "Success",
            "Text saved successfully!"
        )


# Title
title = tk.Label(
    root,
    text="Speech-to-Text Converter",
    font=("Arial", 24, "bold"),
    bg="#F0F6FF",
    fg="#1565C0"
)
title.pack(pady=20)


# Subtitle
subtitle = tk.Label(
    root,
    text="Convert your audio into text easily",
    font=("Arial", 12),
    bg="#F0F6FF",
    fg="#555555"
)
subtitle.pack()


# Upload Button
upload_btn = tk.Button(
    root,
    text="Upload Audio",
    command=upload_audio,
    bg="#1976D2",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=8
)
upload_btn.pack(pady=20)


# File Label
file_label = tk.Label(
    root,
    text="No audio selected",
    bg="#F0F6FF",
    fg="#555555"
)
file_label.pack()


# Language Selection
language_label = tk.Label(
    root,
    text="Select Language:",
    font=("Arial", 12, "bold"),
    bg="#F0F6FF",
    fg="#1565C0"
)
language_label.pack(pady=5)


language_menu = tk.OptionMenu(
    root,
    language_var,
    "English",
    "Tamil"
)

language_menu.config(
    font=("Arial", 11),
    bg="white",
    width=15
)
language_menu.pack(pady=5)


# Convert Button
convert_btn = tk.Button(
    root,
    text="Convert to Text",
    command=convert_audio,
    bg="#0D47A1",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=8
)
convert_btn.pack(pady=15)


# Microphone Button
record_button = tk.Button(
    root,
    text="Record from Microphone",
    command=record_audio,
    bg="#007BFF",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=8
)
record_button.pack(pady=10)


# Text Display
text_box = tk.Text(
    root,
    height=10,
    width=75,
    font=("Arial", 11),
    wrap=tk.WORD,
    relief=tk.GROOVE,
    bd=2
)
text_box.pack(pady=15)


# Save Button
save_btn = tk.Button(
    root,
    text="Save Text",
    command=save_text,
    bg="#1976D2",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    pady=8
)
save_btn.pack(pady=10)


# Status Label
status_label = tk.Label(
    root,
    text="Ready",
    bg="#F0F6FF",
    fg="#1565C0",
    font=("Arial", 10, "bold")
)
status_label.pack(pady=5)


# Run Application
root.mainloop()
