# Virtual Keyboard with Hand Tracking

This project implements a virtual keyboard that allows users to type in any application using hand gestures detected through a webcam. It leverages computer vision to track hand movements and recognize specific gestures for hovering and clicking keys.

## Features

- **Real-time Hand Tracking:** Utilizes the `cvzone` library for robust hand detection and landmark tracking.
- **Interactive QWERTY Keyboard:** Displays a semi-transparent QWERTY keyboard on the screen, allowing you to see the application behind it.
- **Gesture Control:**
  - **Hover:** Move your index finger over a key to highlight it.
  - **Click:** Pinch your index finger and thumb together to type the selected key.
- **Special Keys:** Includes functional Backspace and Spacebar keys.
- **System-Wide Input:** Uses `pynput` to simulate keystrokes, allowing you to type into any active application (e.g., Notepad, web browser).

## Technologies Used

- **Python 3**
- **OpenCV:** For camera feed and image processing.
- **cvzone:** A computer vision library that simplifies hand tracking.
- **pynput:** For controlling and monitoring input devices like the keyboard.

## Setup and Installation

1.  **Prerequisites:**
    - Python 3.7+
    - A webcam connected to your computer.

2.  **Clone the repository (or download the files):**
    ```bash
    git clone <your-repo-url>
    cd VirtualKeyboard
    ```

3.  **Create and activate a virtual environment (recommended):**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

4.  **Install the required libraries:**
    ```bash
    pip install opencv-python cvzone pynput
    ```

## How to Run

Execute the main script from your terminal:

```bash
python main.py
```

A window will open showing your webcam feed with the virtual keyboard overlay. Click on another window (like a text editor) to start typing in it.
