import tkinter as tk
from tkinter import ttk
import threading

class GestureGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gesture Control Dashboard")
        self.root.geometry("900x550")
        self.root.configure(bg="#121212")

        # TITLE
        title = tk.Label(root, text="Gesture Control Dashboard",
                         font=("Segoe UI", 28, "bold"),
                         fg="white", bg="#121212")
        title.pack(pady=20)

        # ACTIVITY LOG
        self.activity_box = tk.Text(root, width=80, height=20,
                                    bg="#0d0d0d", fg="#00ffbf",
                                    font=("Consolas", 12),
                                    relief=tk.FLAT,
                                    insertbackground="white")
        self.activity_box.pack(pady=20)
        self.log("[System] Log Initialized...")

        # BUTTON FRAME
        btn_frame = tk.Frame(root, bg="#121212")
        btn_frame.pack(pady=10)

        # START GESTURE CONTROL
        self.btn_gesture = ttk.Button(btn_frame,
                                      text="Start Gesture Control",
                                      command=self.start_gesture)
        self.btn_gesture.grid(row=0, column=0, padx=15)

    def log(self, msg):
        self.activity_box.insert(tk.END, msg + "\n")
        self.activity_box.see(tk.END)

    def start_gesture(self):
        try:
            import Gesture_Controller
            self.log("[Gesture] Starting Gesture Controller...")

            # Run Gesture Controller in a separate PROCESS (no crash)
            import multiprocessing
            p = multiprocessing.Process(
                target=Gesture_Controller.GestureController().start
            )
            p.start()

            self.log("[Gesture] Gesture Control Running.")
        except Exception as e:
            self.log("[Gesture Error] " + str(e))


if __name__ == "__main__":
    root = tk.Tk()
    gui = GestureGUI(root)
    root.mainloop()
