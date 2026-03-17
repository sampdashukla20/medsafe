from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

PORT = 8000

class MedsafeHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed_path.query)

        symptoms = query.get('symptoms', [''])[0].lower()
        result = ""

        # Simple AI logic
        if "fever" in symptoms and "cough" in symptoms:
            result = "⚠️ Possible Infection. Consult a doctor."
        elif "headache" in symptoms:
            result = "💊 May be stress or dehydration. Drink water and rest."
        elif "chest pain" in symptoms:
            result = "🚨 Emergency! Seek immediate medical help."
        elif symptoms:
            result = "ℹ️ Symptoms unclear. Please consult a healthcare professional."

        # HTML Website
        html = f"""
        <html>
        <head>
            <title>MedsafeAI</title>
            <style>
                body {{ font-family: Arial; background:#f4f6f9; text-align:center; }}
                .box {{ background:white; padding:20px; margin:50px auto; width:300px; border-radius:10px; }}
                input, button {{ padding:10px; width:90%; margin-top:10px; }}
                button {{ background:#2c7be5; color:white; border:none; }}
            </style>
        </head>
        <body>
            <div class="box">
                <h2>MedsafeAI</h2>
                <form method="GET">
                    <input type="text" name="symptoms" placeholder="Enter symptoms" required>
                    <button type="submit">Check</button>
                </form>
                <p>{result}</p>
            </div>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())


# Run server
server = HTTPServer(('localhost', PORT), MedsafeHandler)
print(f"Server running at http://localhost:{PORT}")
server.serve_forever()
