from flask import Flask, render_template, request, send_file
import os
from werkzeug.utils import secure_filename
from stego_utils import encode_image, decode_image

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/encode', methods=['GET', 'POST'])
def encode():
    if request.method == 'POST':
        image = request.files['image']
        message = request.form['message']

        filename = secure_filename(image.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'encoded_' + filename)

        image.save(input_path)
        encode_image(input_path, message, output_path)

        return send_file(output_path, as_attachment=True)

    return render_template('encode.html')


@app.route('/decode', methods=['GET', 'POST'])
def decode():
    message = None
    if request.method == 'POST':
        image = request.files['image']

        filename = secure_filename(image.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(path)

        message = decode_image(path)

    return render_template('decode.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)
