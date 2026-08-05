from PIL import Image

# Convert text to binary
def to_binary(data):
    return ''.join(format(ord(i), '08b') for i in data)

# Convert binary to text
def from_binary(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)

# Encode message into image
def encode():
    img = Image.open("sample.png")
    message = input("Enter secret message: ") + "#####"   # delimiter

    binary_msg = to_binary(message)
    pixels = list(img.getdata())

    new_pixels = []
    data_index = 0

    for pixel in pixels:
        r, g, b = pixel

        if data_index < len(binary_msg):
            r = r & ~1 | int(binary_msg[data_index])
            data_index += 1
        if data_index < len(binary_msg):
            g = g & ~1 | int(binary_msg[data_index])
            data_index += 1
        if data_index < len(binary_msg):
            b = b & ~1 | int(binary_msg[data_index])
            data_index += 1

        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save("encoded.png")
    print("✅ Message hidden in encoded.png")

# Decode message from image
def decode():
    img = Image.open("encoded.png")
    pixels = list(img.getdata())

    binary_data = ""

    for pixel in pixels:
        for value in pixel[:3]:
            binary_data += str(value & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded = ""

    for byte in all_bytes:
        decoded += chr(int(byte, 2))
        if decoded.endswith("#####"):
            break

    print("🔍 Hidden message:", decoded[:-5])

# Menu
print("1. Encode")
print("2. Decode")
choice = input("Choose option: ")

if choice == '1':
    encode()
elif choice == '2':
    decode()
else:
    print("Invalid choice")