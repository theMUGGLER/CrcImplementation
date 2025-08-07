from flask import Flask, request, jsonify, send_from_directory
import socket
import json
from crcutil import text_to_binary, compute_crc, segment_data

app = Flask(__name__, static_folder='')

SERVER_HOST = 'localhost'
SERVER_PORT = 65432
POLYNOMIAL = '100000111'
CHUNK_SIZE = 32

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/compute', methods=['POST'])
def compute():
    data = request.get_json()
    text = data.get('text', '')
    mode = data.get('mode', 'single')
    binary = text_to_binary(text)
    segments = []
    if mode == 'chunk':
        chunks = segment_data(binary, CHUNK_SIZE)
        for chunk in chunks:
            crc = compute_crc(chunk, POLYNOMIAL)
            segments.append({'data': chunk, 'crc': crc})
    else:
        crc = compute_crc(binary, POLYNOMIAL)
        segments.append({'data': binary, 'crc': crc})
    return jsonify({'segments': segments})

@app.route('/send', methods=['POST'])
def send():
    data = request.get_json()
    segments = data.get('segments', [])
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        s.sendall(json.dumps(segments).encode())
    return jsonify({'status': 'sent'})

if __name__ == '__main__':
    app.run(debug=True)