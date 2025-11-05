# servidor_python.py
from xmlrpc.server import SimpleXMLRPCServer

def sumar(a, b):
    print(f"Solicitud recibida: sumar({a}, {b})")
    return a + b

server = SimpleXMLRPCServer(("localhost", 8000))
print("Servidor Python escuchando en http://localhost:8000 ...")
server.register_function(sumar, "sumar")
server.serve_forever()