# Image-Steganography-Tool
🕵️‍♂️ Image Steganography Tool
🔐 Hide Secret Messages Inside Images Using Python
🧠 Overview

The Image Steganography Tool is a Python-based desktop application that allows users to securely hide (encode) secret text messages inside images and later retrieve (decode) them without any visible change in the image.
This project uses Least Significant Bit (LSB) manipulation — a simple yet powerful image processing technique — implemented through PIL (Python Imaging Library) and a Tkinter GUI for easy interaction.

🎯 Objective

To create a simple, efficient, and user-friendly tool that:

Hides secret messages inside images without noticeable alteration.

Retrieves hidden messages safely with 100% accuracy.

Demonstrates practical use of image processing and data security concepts.

⚙️ Technology Stack
Component	Description
🐍 Language	Python 3.x
🖼️ Libraries	Tkinter, PIL (Pillow), ttk
🔒 Algorithm	LSB (Least Significant Bit) Encoding
💾 File Formats	.png, .bmp (lossless formats to retain hidden data)
🧩 Key Features

✅ Encode any text message into an image.
✅ Decode hidden messages from steganographed images.
✅ Clean and modern Tkinter GUI interface.
✅ Uses Progress Bar for real-time encoding status.
✅ Error handling and message prompts for smooth use.
✅ Cross-platform — runs on Windows, Linux, and macOS.

🖼️ How It Works

Encoding (Hiding the Message)

The program reads the image pixel data.

It converts your message into binary form.

Each bit of the message replaces the least significant bit (LSB) of the red channel in each pixel.

The modified image is saved as a new steganographed image.

Decoding (Revealing the Message)

The decoder reads the LSBs of each pixel in the image.

It reconstructs the binary data and converts it back into text.

The hidden message is displayed in the output box.

🧰 GUI Functionalities

Encode Message → Select any .png image and hide a secret text.

Decode Message → Select a steganographed image to reveal the message.

Progress Bar → Shows real-time encoding progress.

Error Handling → Alerts for missing message, invalid file, or I/O issues.

🧠 Core Concept – LSB Steganography

The Least Significant Bit (LSB) technique hides data in the least important bit of each pixel’s color channel (Red, Green, Blue).
For example:
If a pixel’s red channel value is 11001000, changing the last bit to 1 gives 11001001 — the color change is imperceptible to the human eye, but it stores one bit of the hidden message.

🖥️ Sample Workflow

Launch the program.

Enter your secret message.

Click Select Image and Encode.

Choose an output name to save your encoded image.

To decode, click Select Image and Decode and view your hidden message instantly.

🧾 Applications

Secure communication

Digital watermarking

Confidential data transfer

Forensics and cybersecurity demos

🧑‍💻 Future Enhancements

Add password-based encryption before encoding.

Support for multiple file formats (JPG, TIFF).

Extend to audio/video steganography.

Integration with cloud-based message sharing.
