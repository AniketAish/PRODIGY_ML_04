🖐️ Real-time Finger Counter using OpenCV and MediaPipe

This project is a real-time finger counting application that uses a webcam to detect hands and count the number of raised fingers. The application is built with a user-friendly graphical interface using Tkinter.

A GIF or screenshot showing the application detecting a hand and counting the fingers.
✨ Features

    Real-time Hand Detection: Utilizes Google's MediaPipe library for fast and accurate hand landmark detection.

    Accurate Finger Counting: Implements a robust logic to count raised fingers by analyzing the position of finger landmarks.

    User-Friendly GUI: A simple and intuitive interface built with Tkinter that allows users to easily start and stop the webcam feed.

    Cross-Platform: Built with Python and standard libraries, making it runnable on Windows, macOS, and Linux.

    Object-Oriented Structure: The code is organized into a clean, easy-to-understand class (FingerCounterApp).

🛠️ How It Works

The application's functionality is based on a few key technologies:

    OpenCV: Captures the video feed from the system's default webcam. It handles the real-time image processing and displays the final output video stream within the application window.

    MediaPipe Hands: This powerful library from Google detects the presence of hands in the video frame. It then returns a set of 21 landmarks (keypoints) for each detected hand, mapping out the joints and tips of all fingers.

    Counting Logic: The core finger counting logic is implemented by checking the vertical position of the fingertips' landmarks (tip_ids) relative to their corresponding lower joints.

        For the four fingers (index, middle, ring, pinky), a finger is considered "up" if its tip is vertically higher than the joint two positions below it.

        For the thumb, the logic checks its horizontal position relative to a nearby landmark to account for its different orientation.

    Tkinter: This standard Python library is used to create the graphical user interface (GUI). It provides the main window, the canvas for the video feed, and the "Start/Stop Camera" buttons.

🚀 Getting Started

To run this project on your local machine, follow these steps.
1. Prerequisites

    Python 3.8 or higher

    A working webcam connected to your system

2. Installation & Setup

    Clone the repository:

    git clone [https://github.com/AniketNawale01/PRODIGY_ML_04.git](https://github.com/AniketNawale01/PRODIGY_ML_04.git)
    cd PRODIGY_ML_04

    Create a virtual environment (recommended):

        On macOS/Linux:

        python3 -m venv venv
        source venv/bin/activate

        On Windows:

        python -m venv venv
        .\venv\Scripts\activate

    Install the required packages:
    Create a file named requirements.txt in the project directory and add the following lines:

    opencv-python
    mediapipe
    Pillow
    numpy

    Then, install them using pip:

    pip install -r requirements.txt

3. Running the Application

Execute the main Python script from your terminal:

python main.py

The application window will appear. Click the "Start Camera" button to begin the finger counting session.
📄 Code Structure

    main.py: The single script containing the entire application logic.

        FingerCounterApp class: An object-oriented structure that encapsulates all the components and logic of the app.

            __init__(): Initializes the UI, MediaPipe, and other variables.

            create_widgets(): Sets up all the Tkinter GUI elements.

            toggle_camera(): Handles the logic for the start/stop button.

            update_frame(): The main loop that reads a frame from the webcam, processes it, and updates the GUI.

            process_frame(): Contains the core logic for hand detection and finger counting.

            on_closing(): Ensures the webcam is properly released when the application window is closed.

📄 License

This project is licensed under the MIT License. See the LICENSE file for more details.
