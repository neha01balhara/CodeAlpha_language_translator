# Language Translation Tool

A simple, beginner-friendly desktop application built with **Python** and
**Tkinter** that translates text between languages using the
**deep-translator** library (powered by Google Translate).

This project was built as **Task 1** of an AI internship.

---

## Features

- Clean, simple Tkinter GUI (no unnecessary styling).
- Enter any text you want to translate.
- Choose a **source language** (or leave it on "Auto Detect").
- Choose a **target language** from a dropdown list.
- Click **Translate** to see the result instantly.
- Click **Clear** to reset both text boxes.
- Friendly pop-up messages for:
  - Empty input text.
  - Missing language selection.
  - Internet connection / API errors.

---

## Project Structure

```
Task-1-NehaBalhara/
│── language_translator.py   # Main application (single file)
│── README.md                 # Project documentation (this file)
│── requirements.txt          # Python dependencies
```

---

## Requirements

- Python 3.7 or higher
- An active internet connection (Google Translate is an online service)
- `deep-translator` library (see `requirements.txt`)

> **Note:** `tkinter` is included with most standard Python installations
> and does not need to be installed separately. If it's missing on Linux,
> install it with: `sudo apt-get install python3-tk`

---

## Installation

1. **Clone or download** this project folder.
2. Open a terminal inside the `Task-1-NehaBalhara` folder.
3. Install the required library:

   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

From inside the project folder, run:

```bash
python language_translator.py
```

A window titled **"Language Translation Tool"** will open.

---

## How to Use

1. Type or paste the text you want to translate into the top text box.
2. Select the **source language** from the "From" dropdown
   (or keep it as "Auto Detect" to let the tool figure it out).
3. Select the **target language** from the "To" dropdown.
4. Click the **Translate** button.
5. The translated text will appear in the bottom text box.
6. Click **Clear** at any time to empty both text boxes and start over.

---

## Example Output (Screenshot Description)

Since this is a desktop GUI app, here is a description of what the
interface looks like when running:

- **Top:** A bold title, "Language Translation Tool".
- **Input box:** A multi-line text box where the user has typed:
  `"Hello, how are you?"`
- **Middle row:** Two dropdown menus side by side:
  - `From: Auto Detect`
  - `To: French`
- **Buttons:** A green **Translate** button and a red **Clear** button,
  placed next to each other.
- **Output box:** A read-only multi-line text box showing the result:
  `"Bonjour, comment allez-vous ?"`

---

## How the Project Works (Explanation)

1. **Language list:** When the app starts, it asks `GoogleTranslator`
   for the full list of supported languages and uses it to fill in the
   "From" and "To" dropdown menus.
2. **User input:** The user types text into the input box and picks
   languages from the dropdowns.
3. **Translate button:** When clicked, the app:
   - Reads the text from the input box.
   - Checks that the text isn't empty (shows a warning if it is).
   - Converts the chosen language names into language codes
     (e.g., "French" → "fr").
   - Sends the text to `GoogleTranslator` for translation.
   - Displays the translated text in the output box.
   - Catches and displays a clear error message if something goes
     wrong (e.g., no internet connection).
4. **Clear button:** Simply empties both text boxes so the user can
   start a new translation.
5. **Event loop:** `window.mainloop()` keeps the application running
   and responsive to button clicks until the window is closed.

---

## Possible Future Improvements

- Add a "Swap languages" button.
- Add text-to-speech for the translated text.
- Support translating text from a file.
- Remember the last used languages between sessions.

---

## Author

**Neha Balhara**
AI Internship — Task 1
