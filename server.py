from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__, static_folder='.', template_folder='.')

PORT = int(os.environ.get('PORT', 3000))

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_file(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    print(f"🚀 Server is running at http://localhost:{PORT}")
    print(f"✨ Open your browser and navigate to http://localhost:{PORT}")
    app.run(debug=True, port=PORT, host='0.0.0.0')
