from threading import Thread
import ssl
from flask import Flask, request, json, jsonify, abort, Response
from werkzeug.serving import make_server

app = Flask(__name__)
app2 = Flask("app2")

session_id = 0
users = {}

@app.route("/")
def root():
    return ""

@app.route("/login", methods=["POST"])
def login():
    global session_id
    try:
        body = request.get_json()
    except:
        return "", 400
    user = body["user"]
    pwd = body["password"]
    if pwd != "netsec":
        return "", 401

    users[session_id] = user
    print("Saved ", user, " with id ", session_id)

    r = app.make_response("")
    r.set_cookie("session_id", "secret"+str(session_id), secure=True, httponly=True)
    session_id += 1

    return r


@app.route("/me")
def me():
    if request.cookies.get("session_id") is None:
        return "", 401
    if not request.cookies.get("session_id").startswith("secret"):
        return "", 401

    id = int(request.cookies.get("session_id").strip("secret"))

    return jsonify({"user": users[id]}), 200

@app2.route("/whoami")
def mtls():
    sock = request.environ.get('werkzeug.socket')
    if not sock:
        return "", 500

    client_cert = sock.getpeercert()
    if not client_cert:
        return "", 401

    client_cn = dict(x[0] for x in client_cert['subject'])['commonName']
    return client_cn, 200


def run_server(app, port, ssl_context):
    server = make_server("0.0.0.0", port, app, ssl_context=ssl_context, threaded=True)
    server.serve_forever()

if __name__ == "__main__":
    ssl_context8443 = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ssl_context8443.load_cert_chain("cert.pem", "key.pem")

    ssl_context8444 = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ssl_context8444.load_cert_chain("cert.pem", "key.pem")
    ssl_context8444.load_verify_locations("ca.crt")
    ssl_context8444.verify_mode = ssl.CERT_REQUIRED

    t8443 = Thread(target=run_server, args=(app, 8443, ssl_context8443), daemon=True)
    t8444 = Thread(target=run_server, args=(app2, 8444, ssl_context8444), daemon=True)

    t8443.start()
    t8444.start()

    t8444.join()
    t8443.join()
