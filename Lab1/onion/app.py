from threading import Thread
import ssl
from flask import Flask, request, json, jsonify, abort, Response
from werkzeug.serving import make_server

app = Flask(__name__)
app2 = Flask("app2")

token = ""

@app.route("/")
def root():
    return ""

@app.route("/claim", methods=["POST"])
def login():
    global token
    token = request.data
    print("saved token ", token)
    return ""


@app2.route("/claim")
def me():
    print("returning token ", token)
    return token



def run_server(app, port):
    server = make_server("0.0.0.0", port, app, threaded=True)
    server.serve_forever()

if __name__ == "__main__":
    t8443 = Thread(target=run_server, args=(app, 8191), daemon=True)
    t8444 = Thread(target=run_server, args=(app2, 8090), daemon=True)

    t8443.start()
    t8444.start()

    t8444.join()
    t8443.join()
