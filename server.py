import socket
import json
from crcutil import binary_to_text, compute_crc

HOST = 'localhost'
PORT = 65432
POLYNOMIAL = '100000111'

def handle_connection(conn):
    data = conn.recv(4096)
    segments = json.loads(data.decode())
    errors = []
    full_binary = ''
    for i, seg in enumerate(segments):
        chunk = seg['data']
        recv_crc = seg['crc']
        calc_crc = compute_crc(chunk, POLYNOMIAL)
        if recv_crc != calc_crc:
            errors.append(i)
        full_binary += chunk
    print('Received:', full_binary)
    if errors:
        print(f'Error detected in chunk(s): {errors}')
    else:
        print('No error detected.')
    try:
        text = binary_to_text(full_binary)
    except:
        text = '(non-ASCII data)'
    print('Reconstructed Text:', text)

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f'Server listening on {HOST}:{PORT}...')
        while True:
            conn, addr = s.accept()
            with conn:
                handle_connection(conn)

if __name__ == '__main__':
    main()