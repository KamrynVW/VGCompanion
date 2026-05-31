from flask import Flask
from waitress import serve
import threading
import webbrowser

# Make the Flask Server
app = Flask(__name__)

# Open the browser to the Flask Server (should be portable)
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")
    
if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    serve(app, host="127.0.0.1", port=5000)