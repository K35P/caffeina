# Caffeina

This simple Python script automatically moves the mouse cursor at regular intervals to prevent the computer from going into sleep mode or your status from becoming "Away" on messaging applications like Teams, Slack, etc.

## Features

- Moves the mouse 150 pixels to the right and immediately returns it to its original position.
- Repeats the action every 60 seconds.
- Can be stopped at any time by pressing any key on the keyboard.

## Prerequisites

- Python 3
- The Python libraries `pyautogui` and `keyboard`.

## Installation

1.  Clone this repository or download the `caffeina.py` script.

2.  Open a terminal or command prompt and install the required dependencies using `pip`:

    ```bash
    pip install pyautogui keyboard
    ```

    > **Note**: Depending on your operating system, additional dependencies may be required.
    > - **Linux**: You might need to install `scrot` and other libraries (`sudo apt-get install scrot python3-tk python3-dev`).
    > - **macOS**: You may need to enable accessibility permissions in "System Preferences" -> "Security & Privacy" -> "Accessibility".

## Usage

1.  Open a terminal or command prompt.

2.  Navigate to the directory where you saved the script.

3.  Run the script with the following command:

    ```bash
    python caffeina.py
    ```

    > **Important for Linux/macOS**: You might need to run the script with administrator privileges to allow it to control the mouse and keyboard.
    > ```bash
    > sudo python caffeina.py
    > ```

## How to Stop the Script

To stop the script, switch back to the terminal window where it is running and **press any key** on your keyboard.

A `"Script stopped."` message will appear in the terminal to confirm that it has been stopped.

## Future Development

This script can be a great starting point for developing a more comprehensive desktop tool with a GUI.

Potential enhancements could include:
*   **Customizable Settings**: Allow users to easily change parameters like the movement interval and distance.
*   **Additional Utilities**: Integrate other useful automation tools into a single application.
*   **System Tray Icon**: Allow the tool to run in the background with an icon in the system tray for quick control.
