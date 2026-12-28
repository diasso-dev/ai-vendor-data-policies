"""Fake OpenAI (/v1/chat/completions) and a fake tracing server for every other path.
Each request body is unpacked and searched for the two marker words. Nothing leaves the machine."""
import base64, gzip, http.server, json, re, zlib

ANSWER = {"id": "c1", "object": "chat.completion", "created": 1, "model": "gpt-4o",
          "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "ANSWER-MARKER-77"}}],
          "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}}


def unpack(b, enc=""):
    if enc == "gzip" or b[:2] == b"\x1f\x8b":
        return gzip.decompress(b)
    if enc == "deflate":
        return zlib.decompress(b)
    if enc == "zstd" or b[:4] == b"\x28\xb5\x2f\xfd":
        import zstandard
        return zstandard.ZstdDecompressor().decompressobj().decompress(b)
    return b


def make(seen):
    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def body(self):
            if self.headers.get("Transfer-Encoding", "").lower() != "chunked":
                return self.rfile.read(int(self.headers.get("Content-Length") or 0))
            out = b""
            while True:
                n = int(self.rfile.readline().split(b";")[0], 16)
                chunk = self.rfile.read(n)
                self.rfile.readline()
                if not n:
                    return out
                out += chunk

        def handle_any(self):
            raw, bad = self.body(), False
            try:
                b = unpack(raw, (self.headers.get("Content-Encoding") or "").lower())
            except Exception:
                b, bad = raw, True
            if self.path.endswith("/chat/completions"):
                reply = ANSWER
            else:
                for m in re.findall(rb"[A-Za-z0-9+/=]{200,}", b):  # payloads wrapped in base64
                    try:
                        b += unpack(base64.b64decode(m))
                    except Exception:
                        pass
                seen.append({"path": self.path, "prompt": b"PROMPT-MARKER-42" in b, "answer": b"ANSWER-MARKER-77" in b, "unreadable": bad})
                base = f"http://127.0.0.1:{self.server.server_port}"
                # just enough of each vendor's login and version replies to keep its SDK going
                reply = {"id": "00000000-0000-0000-0000-000000000001", "name": "p", "project": {"id": "p", "name": "p"}, "version": "0.13.0",
                         "org_info": [{"id": "o", "name": "o", "api_url": base, "proxy_url": base}], "instance_flags": {},
                         "batch_ingest_config": {"use_multipart_endpoint": True, "size_limit": 100, "size_limit_bytes": 20971520,
                                                 "scale_up_nthreads_limit": 1, "scale_up_qsize_trigger": 1000}}
            data = json.dumps(reply).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)

        do_GET = do_POST = do_PUT = do_PATCH = do_HEAD = handle_any

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    server.handle_error = lambda *a: None  # an SDK hanging up early is fine; run.py checks what arrived
    return server
