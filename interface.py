import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
from imgstegno import encode, decode  # Import encode and decode functions from your existing script

# Create the main application window
root = tk.Tk()
root.title("Image Steganography")
root.geometry("500x400")
root.configure(bg="#f0f0f0")

# Set the icon for the application window
#root.iconphoto(False, tk.PhotoImage(file="icon.png"))  # Provide a path to your custom icon image

# Header Frame
header_frame = tk.Frame(root, bg="#4a4a4a")
header_frame.pack(fill="x")

header_label = tk.Label(
    header_frame, text="Image Steganography Tool", 
    bg="#4a4a4a", fg="white", font=("Helvetica", 16, "bold")
)
header_label.pack(pady=10)

# Encode section
encode_frame = tk.LabelFrame(root, text="Encode Message", padx=10, pady=10, bg="#f0f0f0", font=("Arial", 12))
encode_frame.pack(padx=20, pady=10, fill="x")

message_label = tk.Label(encode_frame, text="Message to Encode:", bg="#f0f0f0")
message_label.pack(anchor="w")

message_entry = tk.Entry(encode_frame, width=50)
message_entry.pack(anchor="w", pady=5)

encode_button = ttk.Button(encode_frame, text="Select Image and Encode")
encode_button.pack(pady=5)

# Progress bar for encoding
encode_progress = ttk.Progressbar(encode_frame, length=200, mode="determinate")
encode_progress.pack(pady=5)

# Decode section
decode_frame = tk.LabelFrame(root, text="Decode Message", padx=10, pady=10, bg="#f0f0f0", font=("Arial", 12))
decode_frame.pack(padx=20, pady=10, fill="x")

decode_button = ttk.Button(decode_frame, text="Select Image and Decode")
decode_button.pack(pady=5)

# Output message box
output_message = tk.Text(decode_frame, height=4, width=40, wrap="word", state="disabled", bg="#f0f0f0")
output_message.pack(pady=5)

# Helper functions for encoding and decoding
def select_image():
    filename = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.bmp")])
    return filename

def encode_message():
    image_path = select_image()
    if not image_path:
        return
    message = message_entry.get()
    if not message:
        messagebox.showerror("Error", "Please enter a message to encode.")
        return
    output_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Files", "*.png")])
    if not output_path:
        return
    
    # Start encoding process
    try:
        encode_progress["value"] = 0
        root.update_idletasks()
        encode(image_path, message, output_path)
        encode_progress["value"] = 100
        root.update_idletasks()
        messagebox.showinfo("Success", f"Message encoded and saved to {output_path}")
        encode_progress["value"] = 0  # Reset progress bar
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

def decode_message():
    image_path = select_image()
    if not image_path:
        return
    try:
        decoded_message = decode(image_path)
        output_message.config(state="normal")
        output_message.delete(1.0, "end")
        output_message.insert("end", decoded_message)
        output_message.config(state="disabled")
        messagebox.showinfo("Decoded Message", "The message has been decoded successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Update button commands
encode_button.config(command=encode_message)
decode_button.config(command=decode_message)

# Apply a modern style using ttk
style = ttk.Style()
style.configure("TButton", font=("Arial", 10), background="#4a90e2", foreground="white")
style.configure("TLabelFrame", font=("Arial", 12))

# Run the application
root.mainloop()
