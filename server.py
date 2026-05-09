from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):

    def __get_contacts_page(self):
        with open("./pages/contacts.html", "r", encoding="utf-8") as file:
            return file.read()

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(length).decode("utf-8")
        print("POST DATA:", data)

    def do_GET(self):
        try:
            if self.path == "/" or self.path == "/contacts":
                page_content = self.__get_contacts_page()

                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()

                self.wfile.write(page_content.encode("utf-8"))

            else:
                self.send_response(404)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()

                self.wfile.write(b"<h1>404 - Page not found</h1>")

        except Exception:
            self.send_response(500)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()

            self.wfile.write(b"<h1>500 - Server error</h1>")


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")
