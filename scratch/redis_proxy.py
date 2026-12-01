import socket
import threading
import sys

LOCAL_HOST = '127.0.0.1'
LOCAL_PORT = 6379
TARGET_HOST = '172.18.61.42'
TARGET_PORT = 6379

def pipe(source, destination):
    try:
        while True:
            data = source.recv(8192)
            if not data:
                break
            destination.sendall(data)
    except Exception:
        pass
    finally:
        try:
            source.close()
        except:
            pass
        try:
            destination.close()
        except:
            pass

def forward(client_socket):
    try:
        remote_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        remote_socket.connect((TARGET_HOST, TARGET_PORT))
        t1 = threading.Thread(target=pipe, args=(client_socket, remote_socket), daemon=True)
        t2 = threading.Thread(target=pipe, args=(remote_socket, client_socket), daemon=True)
        t1.start()
        t2.start()
    except Exception as e:
        client_socket.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((LOCAL_HOST, LOCAL_PORT))
    server.listen(100)
    print(f"Redis TCP Proxy listening on {LOCAL_HOST}:{LOCAL_PORT} -> {TARGET_HOST}:{TARGET_PORT}")
    sys.stdout.flush()

    while True:
        client_sock, addr = server.accept()
        forward(client_sock)

if __name__ == '__main__':
    main()
