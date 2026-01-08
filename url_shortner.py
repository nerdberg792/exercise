import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler



HOST = "localhost"
PORT = 8000
DB_FILE = "db.json"
BASE_URL = f"http://{HOST}:{PORT}"

BASE62 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

def load_db():
	if not os.path.exists(DB_FILE):
		return {"counter":1 , "urls":{}} 
	with open(DB_FILE , "r") as f:
		return json.load(f)
def save_db(data):
	with open(DB_FILE , "w") as f:
		json.dump(data , f , indent = 4)

db = load_db() 
def encode_base62(n):
	if n == 0:
		return BASE62[0]

	chars = []
	while n > 0:
		n, rem = divmod(n, 62)
		chars.append(BASE62[rem])

	return "".join(reversed(chars))



def decode_base62(s):
	n = 0 
	for c in s :
		n = n * 62 + BASE62.index(c)
	return n 

class URLShortenerHandler(BaseHTTPRequestHandler):
	def do_POST(self):
		if self.path != "/shorten":
			self.send_error(404) 
			return 
		content_length = int(self.headers.get("Content-Length" , 0 )) 
		body = self.rfile.read(content_length)
		try:
			data = json.loads(body) 
			long_url = data.get("url")
		except Exception:
			self.send_error(400, "Invalid JSON")
			return
		if not long_url or not long_url.startswith(("http://", "https://")):
			self.send_error(400, "Invalid URL")
			return
		id_ = db["counter"]
		db["counter"] += 1 
		code = encode_base62(id_)
		db["urls"][code] = long_url
		save_db(db)
		response = {
			"short_url": f"{BASE_URL}/{code}"
		}
		self.send_response(200)
		self.send_header("Content-Type", "application/json")
		self.end_headers()
		self.wfile.write(json.dumps(response).encode())
	def do_GET(self):
		code = self.path.lstrip("/")
		if not code:
			self.send_error(404)
			return 
		long_url = db["urls"].get(code)
		if not long_url:
			self.send_error(404 , "Short URL not found") 
			return 
		self.send_response(302) 
		self.send_header("Location", long_url)
		self.end_headers()
def run():
	server = HTTPServer((HOST, PORT), URLShortenerHandler)
	print(f"URL Shortener running at {BASE_URL}")
	server.serve_forever()
if __name__ == "__main__":
	run()













	


