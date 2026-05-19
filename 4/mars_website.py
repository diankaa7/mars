import os

from flask import Flask, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join('static', 'img')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def allowed_file(filename):
    return (
        '.' in filename
        and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def get_images():
    folder = app.config['UPLOAD_FOLDER']
    if not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)
    return sorted(
        name for name in os.listdir(folder)
        if allowed_file(name)
    )


@app.route('/')
def index():
    return redirect(url_for('galery'))


@app.route('/galery', methods=['GET', 'POST'])
def galery():
    if request.method == 'POST':
        file = request.files.get('file')
        if file and file.filename and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return redirect(url_for('galery'))
    return render_template('galery.html', images=get_images())


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)
