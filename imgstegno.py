from PIL import Image

def encode(image_path, message, output_path):
    # Load the image
    image = Image.open(image_path)
    encoded_image = image.copy()
    
    # Convert message to binary with a delimiter
    binary_message = ''.join(format(ord(char), '08b') for char in message) + '11111111'  # Using '11111111' as a delimiter
    data_index = 0
    message_length = len(binary_message)

    pixels = list(encoded_image.getdata())

    for i in range(len(pixels)):
        pixel = list(pixels[i])
        if data_index < message_length:
            # Change the LSB of the red channel
            pixel[0] = (pixel[0] & ~1) | int(binary_message[data_index])
            pixels[i] = tuple(pixel)
            data_index += 1
        else:
            break
    
    # Put modified pixels back into the image
    encoded_image.putdata(pixels)
    encoded_image.save(output_path)
    print(f"Encoded image saved as {output_path}")

def decode(image_path):
    image = Image.open(image_path)
    binary_message = ''
    
    pixels = list(image.getdata())
    
    for pixel in pixels:
        # Extract the LSB of the red channel
        binary_message += str(pixel[0] & 1)

    # Convert binary message to characters
    message = ''
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i + 8]
        if byte == '11111111':  # Stop decoding at the delimiter
            break
        message += chr(int(byte, 2))
    
    return message

def main():
    while True:
        print("Image Steganography")
        print("1. Encode")
        print("2. Decode")
        choice = input("Enter your choice (1 or 2): ")

        if choice == '1':
            image_path = input("Enter image name (with path): ")
            message = input("Enter message to encode: ")
            output_path = input("Enter output encoded image name (with path): ")
            encode(image_path, message, output_path)

        elif choice == '2':
            image_path = input("Enter encoded image name (with path): ")
            decoded_message = decode(image_path)
            print(f"Decoded message: {decoded_message}")

        else:
            print("Invalid choice. Please try again.")
        
        cont = input("Do you want to continue? (yes/no): ").strip().lower()
        if cont != 'yes':
            break

if __name__ == "__main__":
    main()
