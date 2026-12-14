import socket
from _thread import start_new_thread

store = {}
commands = ["PING", "SET", "ECHO", "GET"]

def handle_client(c):
    cmd_buffer = ""
    try:
        while True:
            data = c.recv(1024)
            if not data:
                print('Bye')
                break
            #c.send(data[::-1])
            cmd_buffer += data.decode()
            if "\n" in cmd_buffer:
                parse_command(cmd_buffer, c)
                cmd_buffer = ""
    finally:
        c.close()


def parse_command(msg:str, c):
    cmds = msg.strip().split("\n")
    print("Received ", len(cmds), "commands")

    for m in cmds:
        cmd = m.split(" ")[0].strip()
        arg = m.split(" ")[1:]
        print("Received command: ", cmd, " Arg: ", arg)
        match cmd:
            case "PING":
                print("respond: PONG")
                c.send("PONG\n".encode())
            case "ECHO":
                print("respond: ECHO")
                r = ' '.join(arg) + "\n"
                c.send(r.encode())
            case "SET":
                print("respond: SET")
                if len(arg) < 2:
                    c.send("ERR\n".encode())
                else:
                    store[arg[0]] = ' '.join(arg[1:])
                    c.send("OK\n".encode())
            case "GET":
                print("respond: GET")
                if len(arg) == 0:
                    c.send("ERR\n".encode())
                try:
                    r = store[arg[0]] + "\n"
                    c.send(r.encode())
                except KeyError:
                    c.send("NOT_FOUND\n".encode())
            case _:
                print("respond: ERR")
                c.send("ERR\n".encode())



def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('0.0.0.0', 9001))
    s.listen(5)
    print("Server running on port 9001")
    while True:
        try:
            c, addr = s.accept()
        except KeyboardInterrupt:
            print("\nShutting down...")
            break
        print('Connected to:', addr[0], ':', addr[1])
        start_new_thread(handle_client, (c,))

if __name__ == '__main__':
    main()
