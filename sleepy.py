import http.server
import socketserver
import time

PORT = 8000

class SleepyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html_content = """
        <!DOCTYPE html>
        <html lang='en'>
        <head>
            <meta charset='UTF-8'>
            <meta name='viewport' content='width=device-width, initial-scale=1.0'>
            <title>Sleepy Server</title>
            <style>
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background-color: #1a1a2e;
                    color: #e0e0e0;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                    text-align: center;
                    overflow: hidden;
                }
                .container {
                    padding: 40px;
                    background-color: #162447;
                    border-radius: 15px;
                    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
                    animation: float 6s ease-in-out infinite;
                }
                h1 {
                    color: #1f4287;
                    font-size: 3rem;
                    text-shadow: 0 0 10px #071e3d;
                }
                p {
                    font-size: 1.2rem;
                }
                .time {
                    font-size: 1.5rem;
                    color: #278ea5;
                    margin-top: 20px;
                    font-weight: bold;
                }
                @keyframes float {
                    0% { transform: translatey(0px); }
                    50% { transform: translatey(-20px); }
                    100% { transform: translatey(0px); }
                }
            </style>
        </head>
        <body>
            <div class='container'>
                <h1>Welcome to the Sleepy Server!</h1>
                <p>This server is taking a little nap. Check back in a moment.</p>
                <p>Current Server Time:</p>
                <div class='time' id='server-time'></div>
            </div>
            <script>
                function updateTime() {
                    const timeElement = document.getElementById('server-time');
                    if (timeElement) {
                        const now = new Date();
                        timeElement.textContent = now.toLocaleTimeString();
                    }
                }
                setInterval(updateTime, 1000);
                updateTime(); // initial call
            </script>
        </body>
        </html>
        """
        self.wfile.write(html_content.encode('utf-8'))

with socketserver.TCPServer(("", PORT), SleepyHandler) as httpd:
    print(f"Serving at port {PORT}")
    print(f"Open your browser and go to http://localhost:{PORT}")
    httpd.serve_forever()
