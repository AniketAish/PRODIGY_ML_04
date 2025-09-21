import cv2
import mediapipe as mp
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import numpy as np

class FingerCounterApp:
    """
    A GUI application for real-time finger counting using OpenCV and MediaPipe.
    """
    def __init__(self, root):
        """
        Initializes the application window and its components.
        """
        self.root = root
        self.root.title("Finger Counter")
        self.root.geometry("1000x800")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # --- MediaPipe Hand Tracking Initialization ---
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=0.7, 
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.tip_ids = [4, 8, 12, 16, 20] # Landmark IDs for the tips of the fingers

        # --- Video Capture ---
        self.cap = None
        self.is_camera_running = False

        # --- UI Elements ---
        self.create_widgets()

    def create_widgets(self):
        """
        Creates and arranges the GUI widgets in the main window.
        """
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Video display label
        self.video_label = ttk.Label(main_frame, background="black")
        self.video_label.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        # Controls frame
        controls_frame = ttk.Frame(main_frame)
        controls_frame.pack(pady=10)
        
        # Start/Stop Button
        self.toggle_button = ttk.Button(
            controls_frame, 
            text="Start Camera", 
            command=self.toggle_camera
        )
        self.toggle_button.pack(side=tk.LEFT, padx=5)

        # Finger count display
        self.count_label = ttk.Label(
            controls_frame, 
            text="Fingers: 0", 
            font=("Helvetica", 24, "bold")
        )
        self.count_label.pack(side=tk.LEFT, padx=20)

    def toggle_camera(self):
        """
        Starts or stops the camera feed.
        """
        if self.is_camera_running:
            self.stop_camera()
        else:
            self.start_camera()

    def start_camera(self):
        """
        Initializes the camera and starts the video processing loop.
        """
        # Attempt to open the default camera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            messagebox.showerror("Camera Error", "Could not open camera. Please check if it is connected and not in use by another application.")
            return

        self.is_camera_running = True
        self.toggle_button.config(text="Stop Camera")
        self.video_loop()

    def stop_camera(self):
        """
        Stops the video loop and releases the camera.
        """
        self.is_camera_running = False
        self.toggle_button.config(text="Start Camera")
        if self.cap:
            self.cap.release()
            self.cap = None
        # Clear the video label
        self.video_label.config(image='')
        self.video_label.image = None
        self.count_label.config(text="Fingers: 0")


    def video_loop(self):
        """
        The main loop that captures a frame, processes it, and updates the GUI.
        """
        if not self.is_camera_running or not self.cap:
            return

        success, frame = self.cap.read()
        if success:
            # Flip the frame horizontally for a mirror-like effect
            frame = cv2.flip(frame, 1)
            
            # Process the frame to count fingers
            processed_frame, finger_count = self.process_frame(frame)

            # Convert the frame for Tkinter display
            img = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
            img_pil = Image.fromarray(img)
            img_tk = ImageTk.PhotoImage(image=img_pil)

            # Update the video label and finger count
            self.video_label.imgtk = img_tk
            self.video_label.config(image=img_tk)
            self.count_label.config(text=f"Fingers: {finger_count}")
        
        # Schedule the next call to this function
        self.root.after(10, self.video_loop)

    def process_frame(self, frame):
        """
        Processes a single video frame to detect hands and count fingers.
        
        Args:
            frame: The input video frame (numpy array).
            
        Returns:
            A tuple containing the processed frame with drawings and the finger count.
        """
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        finger_count = 0
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks on the frame
                self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                
                # Get landmark coordinates
                lm_list = []
                for id, lm in enumerate(hand_landmarks.landmark):
                    h, w, c = frame.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])

                if len(lm_list) != 0:
                    fingers = []
                    
                    # --- Thumb ---
                    # Checks if the thumb tip is to the left/right of the point below it.
                    # This logic depends on whether it's a left or right hand, which we can
                    # determine by comparing the x-coordinates of the wrist and a finger base.
                    if lm_list[0][1] < lm_list[17][1]: # Right Hand (wrist x < pinky base x)
                        if lm_list[self.tip_ids[0]][1] < lm_list[self.tip_ids[0] - 1][1]:
                            fingers.append(1)
                        else:
                            fingers.append(0)
                    else: # Left Hand
                        if lm_list[self.tip_ids[0]][1] > lm_list[self.tip_ids[0] - 1][1]:
                            fingers.append(1)
                        else:
                            fingers.append(0)

                    # --- Other 4 Fingers ---
                    # Checks if the finger tip is above the joint two points below it.
                    for id in range(1, 5):
                        if lm_list[self.tip_ids[id]][2] < lm_list[self.tip_ids[id] - 2][2]:
                            fingers.append(1)
                        else:
                            fingers.append(0)
                            
                    finger_count = fingers.count(1)

        # Display the count on the frame
        cv2.putText(frame, f"Fingers: {finger_count}", (30, 70), 
                    cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)

        return frame, finger_count

    def on_closing(self):
        """
        Handles the window closing event to ensure the camera is released.
        """
        if self.is_camera_running:
            self.stop_camera()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = FingerCounterApp(root)
    root.mainloop()
