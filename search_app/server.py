"""Minimal HTTP server serving the search_app frontend and Python search API."""

import json
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

APP_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(APP_DIR)
SRC_DIR = os.path.join(ROOT_DIR, "src")
CORPUS_FILE = os.path.join(ROOT_DIR, "data", "processed", "corpus_30.json")

if SRC_DIR not in sys.path:
  sys.path.insert(0, SRC_DIR)

from keyword_search import TFIDFSearch
from semantic_search import SemanticSearch

print("Loading search engines...")
tfidf_engine = TFIDFSearch(corpus_file=CORPUS_FILE)
semantic_engine = SemanticSearch(corpus_file=CORPUS_FILE)
print("Search engines ready.")


class SearchHandler(SimpleHTTPRequestHandler):
  """Serves static files from search_app/ and handles /api/search requests."""

  def __init__(self, *args, **kwargs):
    super().__init__(*args, directory=APP_DIR, **kwargs)

  def do_GET(self):
    parsed = urlparse(self.path)
    if parsed.path == "/api/search":
      self._handle_search(parsed.query)
      return
    super().do_GET()

  def _handle_search(self, raw_query: str):
    params = parse_qs(raw_query)
    query = params.get("query", [""])[0].strip()
    mode = params.get("mode", ["keyword"])[0].strip().lower()
    try:
      top_k = max(1, min(30, int(params.get("top_k", ["3"])[0])))
    except ValueError:
      top_k = 3

    if not query:
      self._send_json(400, {"error": "Query parameter is required."})
      return

    engine = semantic_engine if mode == "semantic" else tfidf_engine
    results = engine.search(query, top_k=top_k)
    self._send_json(200, {"query": query, "mode": mode, "results": results})

  def _send_json(self, status_code: int, payload: dict):
    body = json.dumps(payload).encode("utf-8")
    self.send_response(status_code)
    self.send_header("Content-Type", "application/json; charset=utf-8")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)


def main():
  host = "127.0.0.1"
  port = 8000
  server = ThreadingHTTPServer((host, port), SearchHandler)
  print(f"Serving Science Fact search app at http://{host}:{port}")
  try:
    server.serve_forever()
  except KeyboardInterrupt:
    print("\nShutting down server.")
    server.server_close()


if __name__ == "__main__":
  main()
