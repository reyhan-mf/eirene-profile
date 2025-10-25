from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/download_files/<path:filename>')
def download_file(filename):
    """Serve files from the download_files directory"""
    download_folder = os.path.join(app.root_path, 'download_files')
    return send_from_directory(download_folder, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True) # debug=True akan me-reload server secara otomatis saat ada perubahan