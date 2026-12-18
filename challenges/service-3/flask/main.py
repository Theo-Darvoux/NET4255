from flask import Flask, request
import socket
import datetime
from pymongo import MongoClient
import dotenv
import os

dotenv.load_dotenv()

app = Flask(__name__)


try:
    print("J'essaie de me connecter à la bdd")
    uri="mongodb://mongodb:27017"
    client = MongoClient(uri, username=os.getenv("MONGO_INITDB_ROOT_USERNAME"), password=os.getenv("MONGO_INITDB_ROOT_PASSWORD"))

    database = client["thuries"]
    collection = database["connections"]

    @app.route("/")
    def hello_world():
        now = datetime.datetime.now()

        collection.insert_one({
            "ip": request.remote_addr,
            "date": now
        })

        entries = collection.find().sort("date", -1).limit(10)


        entries = [ str(entry["date"]) + " from " + str(entry["ip"]) for entry in entries ]

        last_ten = "<li>" + "</li><li>".join(entries) + "</li>"

        return f"""
        <div>
            <p>Projet flasque de Théo DARVOUX (v2.0) !</p>
            <p>Server Hostname: {socket.gethostname()}</p>
            <p>Current date: {now}</p>
            <p>Last connections : <ul>{last_ten}</ul></p>
        </div>
        """
except Exception as e:
    print("J'ai pas réussi à me connecter à la bdd")
    print(e)
    exit()

