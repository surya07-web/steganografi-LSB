from stegano import lsb

def encode_image(input_image, secret_message, output_image):
    secret = lsb.hide(input_image, secret_message)
    secret.save(output_image)

def decode_image(image_path):
    message = lsb.reveal(image_path)
    if message is None:
        return "Pesan tidak ditemukan"
    return message
