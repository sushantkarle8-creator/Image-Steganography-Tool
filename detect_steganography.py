import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
from imgstegno import decode  # Make sure you have a decode function

# Create the main application window
root = tk.Tk()
root.title("Image Steganography Detection")
root.geometry("600x400")
root.configure(bg="#f0f0f0")

# Header Frame
header_frame = tk.Frame(root, bg="#4a4a4a")
header_frame.pack(fill="x")

header_label = tk.Label(
    header_frame, text="Image Steganography Detection Tool", 
    bg="#4a4a4a", fg="white", font=("Helvetica", 16, "bold")
)
header_label.pack(pady=10)

# Detect Steganography section
detect_frame = tk.LabelFrame(root, text="Detect Steganography", padx=10, pady=10, bg="#f0f0f0", font=("Arial", 12))
detect_frame.pack(padx=20, pady=20, fill="both", expand=True)

detect_button = ttk.Button(detect_frame, text="Select Images and Detect")
detect_button.pack(pady=5)

detection_result_text = tk.Text(detect_frame, wrap="word", height=10, width=60, bg="#ffffff", fg="black", font=("Arial", 10))
detection_result_text.pack(pady=5)

# Helper function for selecting images
def select_images():
    filenames = filedialog.askopenfilenames(filetypes=[("Image Files", "*.png;*.bmp")])
    return filenames

def detect_steganography():
    image_paths = select_images()
    if not image_paths:
        return
    
    detection_result_text.delete(1.0, tk.END)  # Clear previous results
    
    for image_path in image_paths:
        try:
            decoded_message = decode(image_path)
            if decoded_message and decoded_message.strip():
                result_message = f"Image: {image_path}\nSteganographic message detected.\n\n"
                detection_result_text.insert(tk.END, result_message)
            else:
                result_message = f"Image: {image_path}\nNo hidden message detected.\n\n"
                detection_result_text.insert(tk.END, result_message)
        except Exception as e:
            error_message = f"Image: {image_path}\nError occurred during detection: {str(e)}\n\n"
            detection_result_text.insert(tk.END, error_message)

# Update button command
detect_button.config(command=detect_steganography)

# Apply a modern style using ttk
style = ttk.Style()
style.configure("TButton", font=("Arial", 10), background="#4a90e2", foreground="white")
style.configure("TLabelFrame", font=("Arial", 12))

# Run the application
root.mainloop()
