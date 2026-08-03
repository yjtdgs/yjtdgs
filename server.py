import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_PATH = os.path.join(ROOT_DIR, 'html', 'saved_interviews.json')
PORT = 8000


def ensure_storage_file():
    if not os.path.exists(STORAGE_PATH):
        os.makedirs(os.path.dirname(STORAGE_PATH), exist_ok=True)
        with open(STORAGE_PATH, 'w', encoding='utf-8') as f:
            json.dump([], f, ensure_ascii=False, indent=2)


def load_saved_interviews():
    ensure_storage_file()
    try:
        with open(STORAGE_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        return []


def save_saved_interviews(data):
    ensure_storage_file()
    with open(STORAGE_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class InterviewHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == '/load_interviews':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            data = load_saved_interviews()
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
            return
        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        content_length = int(self.headers.get('Content-Length', '0'))
        body = self.rfile.read(content_length).decode('utf-8') if content_length else ''
        try:
            payload = json.loads(body) if body else {}
        except json.JSONDecodeError:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps({'error': '请求体不是有效的 JSON'}).encode('utf-8'))
            return

        if parsed.path == '/save_interview':
            interview = payload
            if not isinstance(interview, dict) or 'id' not in interview:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps({'error': '无效的访谈对象'}).encode('utf-8'))
                return

            saved = load_saved_interviews()
            saved = [item for item in saved if item.get('id') != interview['id']]
            saved.append(interview)
            save_saved_interviews(saved)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(interview, ensure_ascii=False).encode('utf-8'))
            return

        if parsed.path == '/delete_interview':
            if not isinstance(payload, dict) or 'id' not in payload:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps({'error': '无效的删除请求'}).encode('utf-8'))
                return

            interview_id = payload['id']
            saved = load_saved_interviews()
            saved = [item for item in saved if item.get('id') != interview_id]
            save_saved_interviews(saved)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps({'ok': True}).encode('utf-8'))
            return

        self.send_response(404)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(json.dumps({'error': '未找到接口'}).encode('utf-8'))


def run(server_class=HTTPServer, handler_class=InterviewHandler):
    os.chdir(ROOT_DIR)
    ensure_storage_file()
    server_address = ('', PORT)
    httpd = server_class(server_address, handler_class)
    print(f'服务器已启动：http://127.0.0.1:{PORT}/')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\n服务器停止。')
    finally:
        httpd.server_close()


if __name__ == '__main__':
    run()
