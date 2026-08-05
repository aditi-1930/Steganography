from PIL import Image
from utils import to_binary

def encode_image(image_path, message):
    img = Image.open(image_path)
    binary_msg = to_binary(message) + '1111111111111110'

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
    print("✅ Message encoded successfully!")