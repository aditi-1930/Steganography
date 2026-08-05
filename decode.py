from PIL import Image
from utils import from_binary

def decode_image(image_path):
    img = Image.open(image_path)
    pixels = list(img.getdata())

    binary_data = ""

    for pixel in pixels:
        for value in pixel[:3]:
            binary_data += str(value & 1)

    end_marker = '1111111111111110'
    end_index = binary_data.find(end_marker)

    if end_index != -1:
        message = from_binary(binary_data[:end_index])
        print("🔍 Hidden Message:", message)
    else:
        print("❌ No hidden message found")