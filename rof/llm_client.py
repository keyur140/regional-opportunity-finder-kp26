# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Talks to a free local model (Ollama) or any OpenAI-compatible API you add. Deterministic settings."""
from __future__ import annotations

import json
import threading
import os
import time

import requests

from .hashing import sha256_text


class LLMUnavailable(RuntimeError):
    pass


class LLMClient:
    _log_lock = threading.Lock()  # several models may write the call log at the same time

    def __init__(self, cfg: dict, log_path: str | None = None):
        self.provider = cfg.get("provider", "none")
        self.model = cfg.get("model", "qwen2.5:7b-instruct")
        self.base_url = cfg.get("base_url", "http://localhost:11434")
        self.api_key_env = cfg.get("api_key_env", "ROF_API_KEY")
        self.temperature = float(cfg.get("temperature", 0.0))
        self.seed = int(cfg.get("seed", 20261028))
        self.timeout = int(cfg.get("timeout_s", 300))
        self.log_path = log_path

    @property
    def enabled(self) -> bool:
        return self.provider in ("ollama", "openai_compatible")

    def ping(self) -> bool:
        if not self.enabled:
            return False
        try:
            if self.provider == "ollama":
                return requests.get(f"{self.base_url}/api/tags", timeout=5).ok
            return bool(os.environ.get(self.api_key_env))
        except Exception:
            return False

    def model_info(self) -> dict:
        """Exact model identity (Ollama digest) for the manifest."""
        info = {"provider": self.provider, "model": self.model, "base_url": self.base_url}
        if self.provider == "ollama":
            try:
                for m in requests.get(f"{self.base_url}/api/tags", timeout=5).json().get("models", []):
                    if m.get("name") == self.model or m.get("model") == self.model:
                        info["digest"] = m.get("digest")
                        info["size"] = m.get("size")
                        info["details"] = m.get("details")
            except Exception:
                pass
        return info

    def chat(self, system: str, user: str, json_mode: bool = False) -> str:
        if not self.enabled:
            raise LLMUnavailable("No language model configured (llm.provider = none)")
        t0 = time.time()
        if self.provider == "ollama":
            body = {"model": self.model, "stream": False,
                    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
                    "options": {"temperature": self.temperature, "seed": self.seed}}
            if json_mode:
                body["format"] = "json"
            try:
                r = requests.post(f"{self.base_url}/api/chat", json=body, timeout=self.timeout)
                r.raise_for_status()
            except Exception as e:
                raise LLMUnavailable(str(e))
            text = r.json()["message"]["content"]
        else:
            key = os.environ.get(self.api_key_env)
            if not key:
                raise LLMUnavailable(f"Set the {self.api_key_env} environment variable")
            body = {"model": self.model, "temperature": self.temperature, "seed": self.seed,
                    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
            if json_mode:
                body["response_format"] = {"type": "json_object"}
            try:
                r = requests.post(f"{self.base_url.rstrip('/')}/chat/completions", json=body, timeout=self.timeout,
                                  headers={"Authorization": f"Bearer {key}"})
                r.raise_for_status()
            except Exception as e:
                raise LLMUnavailable(str(e))
            text = r.json()["choices"][0]["message"]["content"]
        self._log(system, user, text, time.time() - t0)
        return text

    def _log(self, system, user, text, secs):
        if not self.log_path:
            return
        rec = {"provider": self.provider, "model": self.model, "temperature": self.temperature, "seed": self.seed,
               "prompt_sha256": sha256_text(system + "\n" + user), "response_sha256": sha256_text(text),
               "seconds": round(secs, 3), "system": system, "user": user, "response": text}
        with LLMClient._log_lock, open(self.log_path, "a") as f:
            f.write(json.dumps(rec) + "\n")
