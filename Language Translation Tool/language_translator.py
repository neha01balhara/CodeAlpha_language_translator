"""
Language Translation Tool
--------------------------
A simple GUI application that translates text from one language to
another using the deep-translator library (GoogleTranslator).

Author: Neha Balhara
Task: Task-1 - AI Internship Project

How it works (short version):
1. The user types some text into the input box.
2. The user picks a source language and a target language from dropdowns.
3. When "Translate" is clicked, the program sends the text to Google
   Translate (via the deep-translator library) and shows the result.
4. The "Clear" button empties both the input and output boxes.
"""

# ---- Imports ----
import tkinter as tk
from tkinter import ttk, messagebox

from deep_translator import GoogleTranslator
from deep_translator.exceptions import (
    LanguageNotSupportedException,
    NotValidPayload,
    TranslationNotFound,
)


# ---------------------------------------------------------------------
# STEP 1: Get the list of languages supported by GoogleTranslator
# ---------------------------------------------------------------------
# GoogleTranslator().get_supported_languages() returns a dictionary
# like {"english": "en", "hindi": "hi", ...}. We convert the language
# names into a nicely capitalized list to show in the dropdown menus,
# and keep a dictionary handy to convert a chosen name back to its code.

supported_languages = GoogleTranslator().get_supported_languages(as_dict=True)
# Example: {"english": "en", "french": "fr", ...}

# Build a list like ["Auto Detect", "English", "French", ...] for the
# source language dropdown (auto-detect is only valid for the source).
language_names = sorted(name.title() for name in supported_languages.keys())
source_language_options = ["Auto Detect"] + language_names
target_language_options = language_names


def get_language_code(language_name):
    """
    Convert a language name shown in the dropdown (e.g. "French")
    back into the short code GoogleTranslator understands (e.g. "fr").
    "Auto Detect" is converted to "auto".
    """
    if language_name == "Auto Detect":
        return "auto"
    return supported_languages[language_name.lower()]


# ---------------------------------------------------------------------
# STEP 2: Define what happens when the Translate button is clicked
# ---------------------------------------------------------------------
def translate_text():
    """Read the input text, translate it, and show the result."""

    # Get the text typed by the user (strip removes extra spaces/newlines)
    input_text = input_textbox.get("1.0", tk.END).strip()

    # ---- Handle empty input ----
    if input_text == "":
        messagebox.showwarning("Empty Input", "Please enter some text to translate.")
        return

    # Get the chosen languages from the dropdown menus
    source_choice = source_lang_var.get()
    target_choice = target_lang_var.get()

    if source_choice == "" or target_choice == "":
        messagebox.showwarning(
            "Missing Selection", "Please select both source and target languages."
        )
        return

    # Convert language names to the codes required by GoogleTranslator
    source_code = get_language_code(source_choice)
    target_code = get_language_code(target_choice)

    # ---- Try to translate, and handle possible errors ----
    try:
        translator = GoogleTranslator(source=source_code, target=target_code)
        translated_text = translator.translate(input_text)

        # Show the translated text in the output box.
        # We enable it, clear old text, insert new text, then disable it
        # again so the user cannot accidentally type in the output box.
        output_textbox.config(state="normal")
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert(tk.END, translated_text)
        output_textbox.config(state="disabled")

    except (LanguageNotSupportedException, NotValidPayload, TranslationNotFound) as error:
        # Errors related to the translation request itself
        messagebox.showerror("Translation Error", f"Could not translate text.\n{error}")

    except Exception as error:
        # Any other error is most likely a network/internet/API problem
        messagebox.showerror(
            "Connection Error",
            "Translation failed. Please check your internet connection and try again.\n\n"
            f"Details: {error}",
        )


# ---------------------------------------------------------------------
# STEP 3: Define what happens when the Clear button is clicked
# ---------------------------------------------------------------------
def clear_text():
    """Clear both the input and output text boxes."""
    input_textbox.delete("1.0", tk.END)

    output_textbox.config(state="normal")
    output_textbox.delete("1.0", tk.END)
    output_textbox.config(state="disabled")


# ---------------------------------------------------------------------
# STEP 4: Build the GUI window
# ---------------------------------------------------------------------
window = tk.Tk()
window.title("Language Translation Tool")
window.geometry("600x500")
window.resizable(False, False)

# ---- Title label ----
title_label = tk.Label(
    window, text="Language Translation Tool", font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# ---- Input text box ----
input_label = tk.Label(window, text="Enter text to translate:", font=("Arial", 10))
input_label.pack(anchor="w", padx=20)

input_textbox = tk.Text(window, height=6, width=65, wrap="word", font=("Arial", 10))
input_textbox.pack(padx=20, pady=5)

# ---- Frame to hold the two language dropdowns side by side ----
language_frame = tk.Frame(window)
language_frame.pack(pady=10)

# -- Source language dropdown --
source_label = tk.Label(language_frame, text="From:", font=("Arial", 10))
source_label.grid(row=0, column=0, padx=5)

source_lang_var = tk.StringVar(value="Auto Detect")
source_lang_dropdown = ttk.Combobox(
    language_frame,
    textvariable=source_lang_var,
    values=source_language_options,
    state="readonly",
    width=20,
)
source_lang_dropdown.grid(row=0, column=1, padx=5)

# -- Target language dropdown --
target_label = tk.Label(language_frame, text="To:", font=("Arial", 10))
target_label.grid(row=0, column=2, padx=5)

target_lang_var = tk.StringVar(value="English")
target_lang_dropdown = ttk.Combobox(
    language_frame,
    textvariable=target_lang_var,
    values=target_language_options,
    state="readonly",
    width=20,
)
target_lang_dropdown.grid(row=0, column=3, padx=5)

# ---- Frame to hold the Translate and Clear buttons side by side ----
button_frame = tk.Frame(window)
button_frame.pack(pady=10)

translate_button = tk.Button(
    button_frame,
    text="Translate",
    command=translate_text,
    width=15,
    bg="#4CAF50",
    fg="white",
)
translate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    width=15,
    bg="#f44336",
    fg="white",
)
clear_button.grid(row=0, column=1, padx=10)

# ---- Output text box ----
output_label = tk.Label(window, text="Translated text:", font=("Arial", 10))
output_label.pack(anchor="w", padx=20)

# state="disabled" so the user can view but not edit the translated text
output_textbox = tk.Text(
    window, height=6, width=65, wrap="word", font=("Arial", 10), state="disabled"
)
output_textbox.pack(padx=20, pady=5)

# ---------------------------------------------------------------------
# STEP 5: Start the GUI event loop
# ---------------------------------------------------------------------
# This line keeps the window open and listening for button clicks, etc.
window.mainloop()
