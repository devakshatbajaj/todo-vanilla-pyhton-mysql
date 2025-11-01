from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",          # change if needed
    password="",          # add your password if any
    database="Myproject"  # ✅ your DB name
)
cursor = db.cursor()

# Temporary list to store tasks
tasks = []

class SimplePostAPI(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        # Handle CORS preflight
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def do_POST(self):
        if self.path == "/add-task":  # API Endpoint
            
            content_length = int(self.headers["Content-Length"])

            post_data = self.rfile.read(content_length)
            
            # Parse form-data
            data = json.loads(post_data.decode())
            print(data)
            
            # Extract values from form-data
            task = {
                "title": data.get("title", [""]),
                "message": data.get("message", [""]),
                "due_date": data.get("due_date", [""])
            }

            print("title ",task["title"])
            print("message ",task["message"])
            print("due_date ",task["due_date"])

            # Insert into MySQL
            sql = "INSERT INTO Todo (title, message, due_date) VALUES (%s, %s, %s)"
            val = (data.get("title"),data.get("message"), data.get("due_date"))
            cursor.execute(sql, val)
            db.commit()

            print("Task inserted into MySQL")

            # Send response
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
    
            self.end_headers()
            response = {"status": "success", "message": "Task added successfully"}
            self.wfile.write(json.dumps(response).encode())


        

# Run server
if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SimplePostAPI)
    print("POST API running at http://localhost:8000")
    server.serve_forever()

