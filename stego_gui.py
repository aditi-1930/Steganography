from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image

filename = ""

# Convert text to binary
def to_binary(data):
    return ''.join(format(ord(i), '08b') for i in data)

# Convert binary to text
def from_binary(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)

# Select image
def select_image():
    global filename
    filename = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
    if filename:
        path_label.config(text=filename)

# Encode function
def encode():
    global filename

    if not filename:
        messagebox.showerror("Error", "Select an image first!")
        return

    message = text_entry.get("1.0", END).strip()
    if message == "":
        messagebox.showerror("Error", "Enter a message!")
        return

    try:
        img = Image.open(filename).convert("RGB")  # FIXED HERE
    except:
        messagebox.showerror("Error", "Cannot open image!")
        return

    message += "#####"
    binary_msg = to_binary(message)

    pixels = list(img.getdata())

    # Message size check
    max_bytes = len(pixels) * 3 // 8
    if len(message) > max_bytes:
        messagebox.showerror("Error", "Message too long for this image!")
        return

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

    messagebox.showinfo("Success", "Message encoded successfully as encoded.png")

# Decode function
def decode():
    global filename

    if not filename:
        messagebox.showerror("Error", "Select an image first!")
        return

    try:
        img = Image.open(filename).convert("RGB")  # FIXED HERE
    except:
        messagebox.showerror("Error", "Cannot open image!")
        return

    pixels = list(img.getdata())

    binary_data = ""
    for pixel in pixels:
        for value in pixel:
            binary_data += str(value & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded = ""

    for byte in all_bytes:
        decoded += chr(int(byte, 2))
        if decoded.endswith("#####"):
            break

    if "#####" in decoded:
        messagebox.showinfo("Hidden Message", decoded[:-5])
    else:
        messagebox.showwarning("Result", "No hidden message found!")

# GUI setup
root = Tk()
root.title("StegoSafe - Image Steganography")
root.geometry("500x420")
root.resizable(False, False)

Label(root, text="Steganography Tool", font=("Arial", 16, "bold")).pack(pady=10)

Button(root, text="Select Image", command=select_image, width=20).pack()

path_label = Label(root, text="No file selected", wraplength=400)
path_label.pack(pady=5)

Label(root, text="Enter Secret Message:").pack()

text_entry = Text(root, height=6, width=45)
text_entry.pack()

Button(root, text="Encode", command=encode, bg="green", fg="white", width=20).pack(pady=10)
Button(root, text="Decode", command=decode, bg="blue", fg="white", width=20).pack()

root.mainloop()