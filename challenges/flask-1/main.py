from flask import Flask
import socket
import datetime
app = Flask(__name__)

@app.route("/")
def hello_world():
    now = datetime.datetime.now()
    
    return f"""
        <div>
            <p>Projet flasque de Théo DARVOUX (v1.0) !</p>
            <p>Server Hostname: {socket.gethostname()}</p>
            <p>Current date: {now}</p>
        </div>
    """