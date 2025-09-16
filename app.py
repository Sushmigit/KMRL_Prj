from flask import Flask, render_template, request
from ocr_utils import extract_text_from_file
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        uploaded_file = request.files['document']
        if uploaded_file.filename != '':
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], uploaded_file.filename)
            uploaded_file.save(filepath)

            text = extract_text_from_file(filepath)

            result = {
                'filename': uploaded_file.filename,
                'text': text
            }

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
