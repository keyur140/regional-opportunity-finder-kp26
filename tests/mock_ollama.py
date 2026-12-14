# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""A fake Ollama server for testing the AI code paths end to end WITHOUT a real model.

It is NOT a language model: it ranks by a fixed rule and writes text that copies the given facts.
Results produced with it must never be reported as method C results.
Run:  python tests/mock_ollama.py  (listens on http://127.0.0.1:11434)
"""
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer


def reply(system: str, user: str, json_mode: bool) -> str:
    if json_mode and "Candidates:" in user:
        rows = json.loads(user.split("Candidates:\n")[1].split("\nRank")[0])
        rows.sort(key=lambda r: -(0.5 * (r.get("ml_prob") or 0) + 0.5 * r["density"]))
        return json.dumps({"ranking": [r["code"] for r in rows]})
    if "Facts:" in user:
        facts = re.search(r"Facts: (\[.*?\])\n", user, re.S) or re.search(r"Facts:\n(\[.*\])\n", user, re.S)
        try:
            fl = json.loads(facts.group(1))
        except Exception:
            fl = []
        bits = [f"{f.get('name', f.get('id'))} is {f['value']}" for f in fl[:4] if f.get("value") is not None]
        if not bits:
            bits = [f.get("fact", "") for f in fl[:3]]
        return "Based only on the checked facts: " + "; ".join(bits) + ". These are chances, not promises."
    return "I can only answer from the checked facts."


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"models": [{"name": "mock"}]}')

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        msgs = body["messages"]
        text = reply(msgs[0]["content"], msgs[-1]["content"], body.get("format") == "json")
        out = json.dumps({"message": {"role": "assistant", "content": text}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(out)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 11434), H).serve_forever()
