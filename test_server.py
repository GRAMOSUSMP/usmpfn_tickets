import http.server
import socketserver

PORT = 8000
class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = http.server.SimpleHTTPRequestHandler.extensions_map.copy()
    extensions_map.update({
        '.php': 'text/html',
        '.blade.php': 'text/html',
    })

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Servidor de prueba iniciado en http://localhost:{PORT}")
    print("Para probar las vistas de soporte visita:")
    print(f"- http://localhost:{PORT}/resources/views/soporte/tickets-usuario.blade.php")
    print(f"- http://localhost:{PORT}/resources/views/soporte/tickets-tecnico.blade.php")
    print(f"- http://localhost:{PORT}/resources/views/soporte/tickets-admin.blade.php")
    print("Presiona Ctrl+C para detener el servidor.")
    httpd.serve_forever()
