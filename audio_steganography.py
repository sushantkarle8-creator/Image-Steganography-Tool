import wave
import tkinter as tk
from tkinter import filedialog, messagebox

# Encoding the message into the audio
def encode_audio(input_audio, output_audio, message):
    try:
        # Open the audio file
        song = wave.open(input_audio, mode='rb')
        frame_bytes = bytearray(list(song.readframes(song.getnframes())))

        # Append the delimiter to the message
        message = message + int((len(frame_bytes) - (len(message) * 8 * 8)) / 8) * '#'
        message_bits = list(map(int, ''.join([bin(ord(i)).lstrip('0b').rjust(8, '0') for i in message])))

        # Replace the LSB of each byte of the audio data by one bit from the message
        for i, bit in enumerate(message_bits):
            frame_bytes[i] = (frame_bytes[i] & 254) | bit

        # Create a new audio file
        frame_modified = bytes(frame_bytes)
        with wave.open(output_audio, 'wb') as fd:
            fd.setparams(song.getparams())
            fd.writeframes(frame_modified)

        song.close()
        messagebox.showinfo("Success", "Message encoded successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to encode message: {e}")

# Decoding the message from the audio
def decode_audio(stego_audio):
    try:
        song = wave.open(stego_audio, mode='rb')
        frame_bytes = bytearray(list(song.readframes(song.getnframes())))

        # Extract the LSB of each byte
        extracted_bits = [frame_bytes[i] & 1 for i in range(len(frame_bytes))]
        decoded_message = "".join(chr(int("".join(map(str, extracted_bits[i:i + 8])), 2)) for i in range(0, len(extracted_bits), 8))

        # Cut off the filler characters
        decoded_message = decoded_message.split("###")[0]

        song.close()
        messagebox.showinfo("Decoded Message", f"Decoded message: {decoded_message}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to decode message: {e}")

# Function to select an input audio file
def select_input_file():
    file_path = filedialog.askopenfilename(filetypes=[("WAV Files", "*.wav")])
    input_entry.delete(0, tk.END)
    input_entry.insert(0, file_path)

# Function to select an output audio file
def select_output_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[("WAV Files", "*.wav")])
    output_entry.delete(0, tk.END)
    output_entry.insert(0, file_path)

# Function to clear all input fields
def clear_fields():
    input_entry.delete(0, tk.END)
    output_entry.delete(0, tk.END)
    message_entry.delete(0, tk.END)

# Function to handle encoding
def handle_encode():
    input_audio = input_entry.get()
    output_audio = output_entry.get()
    message = message_entry.get()

    if not input_audio or not output_audio or not message:
        messagebox.showerror("Input Error", "Please provide all inputs for encoding.")
        return

    encode_audio(input_audio, output_audio, message)

# Function to handle decoding
def handle_decode():
    input_audio = input_entry.get()

    if not input_audio:
        messagebox.showerror("Input Error", "Please provide an input audio file for decoding.")
        return

    decode_audio(input_audio)

# Tkinter GUI Setup
root = tk.Tk()
root.title("Audio Steganography Tool")
root.geometry("500x350")
root.resizable(False, False)

# Heading Label
heading_label = tk.Label(root, text="Audio Steganography", font=("Helvetica", 16, "bold"))
heading_label.pack(pady=10)

# Input file selection
frame1 = tk.Frame(root)
frame1.pack(pady=5)
tk.Label(frame1, text="Input Audio File:").pack(side=tk.LEFT, padx=5)
input_entry = tk.Entry(frame1, width=30)
input_entry.pack(side=tk.LEFT, padx=5)
tk.Button(frame1, text="Browse", command=select_input_file).pack(side=tk.LEFT, padx=5)

# Output file selection (only for encoding)
frame2 = tk.Frame(root)
frame2.pack(pady=5)
tk.Label(frame2, text="Output Audio File (Encode):").pack(side=tk.LEFT, padx=5)
output_entry = tk.Entry(frame2, width=30)
output_entry.pack(side=tk.LEFT, padx=5)
tk.Button(frame2, text="Save As", command=select_output_file).pack(side=tk.LEFT, padx=5)

# Message entry for encoding
frame3 = tk.Frame(root)
frame3.pack(pady=5)
tk.Label(frame3, text="Message (Encode):").pack(side=tk.LEFT, padx=5)
message_entry = tk.Entry(frame3, width=30)
message_entry.pack(side=tk.LEFT, padx=5)

# Encode and Decode Buttons
frame4 = tk.Frame(root)
frame4.pack(pady=20)
tk.Button(frame4, text="Encode", command=handle_encode, width=15).pack(side=tk.LEFT, padx=10)
tk.Button(frame4, text="Decode", command=handle_decode, width=15).pack(side=tk.LEFT, padx=10)

# Clear Fields Button
tk.Button(root, text="Clear", command=clear_fields, width=10).pack(pady=10)

# Start the Tkinter main loop
root.mainloop()
