from flask import Flask, render_template, request, send_file
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# أداة تغيير الحجم
@app.route('/resize', methods=['POST'])
def resize_image():
    file = request.files['file']
    width = int(request.form['width'])
    height = int(request.form['height'])
    image = Image.open(file)
    image = image.resize((width, height))
    img_io = io.BytesIO()
    image.save(img_io, 'PNG')
    img_io.seek(0)
    return send_file(img_io, mimetype='image/png', as_attachment=True, download_name='resized.png')

# أداة إزالة الخلفية
@app.route('/remove_bg', methods=['POST'])
def remove_bg():
    file = request.files['file']
    input_bytes = file.read()
    output_bytes = remove(input_bytes)
    image = Image.open(io.BytesIO(output_bytes))
    img_io = io.BytesIO()
    image.save(img_io, 'PNG')
    img_io.seek(0)
    return send_file(img_io, mimetype='image/png', as_attachment=True, download_name='no_bg.png')

# أداة تحويل الصيغة
@app.route('/convert', methods=['POST'])
def convert_image():
    file = request.files['file']
    format = request.form['format'].upper()
    if format == 'JPG':
        format = 'JPEG'
    image = Image.open(file)
    img_io = io.BytesIO()
    image.convert("RGB").save(img_io, format)
    img_io.seek(0)
    return send_file(img_io, mimetype=f'image/{format.lower()}', as_attachment=True, download_name=f'converted.{format.lower()}')

if __name__ == "__main__":
    app.run(debug=True)