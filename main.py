from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os

# Caminho do arquivo de dados
DATA_FILE = 'dados.json'

# Inicializa o JSON se não existir
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump({"pedidos": 0, "ticket": 0}, f)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('index.html', 'rb') as f:
                self.wfile.write(f.read())
        elif self.path == '/dados':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            with open(DATA_FILE, 'r') as f:
                self.wfile.write(f.read().encode())
        elif self.path == '/venda':
            # Lógica de atualização
            with open(DATA_FILE, 'r+') as f:
                data = json.load(f)
                data['pedidos'] += 1
                data['ticket'] += 50 # Exemplo de incremento
                f.seek(0)
                json.dump(data, f)
                f.truncate()
            self.send_response(200)
            self.end_headers()

server = HTTPServer(('0.0.0.0', 8000), Handler)
print("Modus Server rodando na porta 8000...")
server.serve_forever()
