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


class _Shard:
    """Split the AI tasks of one run over many machines (execution setting, not a study setting).

    ROF_LLM_SHARD=i/n          this job answers the tasks whose cache key (SHA-256 of model, settings and prompt)
                               gives i when divided by n; every other task raises LLMUnavailable at once
    ROF_LLM_SHARD_MODEL=name   this job answers tasks of this model only
    ROF_LLM_SHARD_JSON_ONLY=1  this job answers only re-ranking tasks (JSON answers), not written plans, because
                               plan prompts depend on re-ranking answers that other jobs give
    A shard job writes its answers to ROF_LLM_CACHE; its own outputs are not results. The final run reads the merged
    cache, so every answer is the one the model gave once for exactly that prompt."""

    def __init__(self, spec: str):
        i, n = spec.split("/")
        self.i, self.n = int(i), int(n)
        self.model = os.environ.get("ROF_LLM_SHARD_MODEL") or None
        self.json_only = os.environ.get("ROF_LLM_SHARD_JSON_ONLY") == "1"

    def owns(self, model: str, key: str, json_mode: bool) -> bool:
        if self.model and model != self.model:
            return False
        if self.json_only and not json_mode:
            return False
        return int(key, 16) % self.n == self.i


def _shard() -> _Shard | None:
    spec = os.environ.get("ROF_LLM_SHARD")
    return _Shard(spec) if spec else None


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
        if _shard() is not None:   # shard job: every model counts as present; answers come from the cache or this job
            return True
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

    # Resume cache (execution setting, not a study setting): with ROF_LLM_CACHE=<file.jsonl> every answer is also
    # appended to that file, and a later run with the same file reuses an answer for exactly the same model,
    # settings and prompt instead of asking again. Used to continue a long run that a time limit stopped. The
    # answer is the one the model gave; every reuse is marked "cached": true in logs/llm_calls.jsonl.
    _cache: dict | None = None

    def _cache_key(self, system: str, user: str, json_mode: bool) -> str:
        return sha256_text(json.dumps([self.provider, self.model, self.temperature, self.seed, bool(json_mode), system, user]))

    @classmethod
    def _load_cache(cls) -> dict:
        if cls._cache is None:
            cls._cache = {}
            p = os.environ.get("ROF_LLM_CACHE")
            if p and os.path.exists(p):
                with open(p) as f:
                    for line in f:
                        try:
                            r = json.loads(line)
                            cls._cache[r["key"]] = r["text"]
                        except Exception:
                            continue
        return cls._cache

    def chat(self, system: str, user: str, json_mode: bool = False) -> str:
        if not self.enabled:
            raise LLMUnavailable("No language model configured (llm.provider = none)")
        t0 = time.time()
        cpath = os.environ.get("ROF_LLM_CACHE")
        if cpath:
            key = self._cache_key(system, user, json_mode)
            cache = self._load_cache()
            if key in cache:
                self._log(system, user, cache[key], 0.0, cached=True)
                return cache[key]
            sh = _shard()
            if sh is not None and not sh.owns(self.model, key, json_mode):
                raise LLMUnavailable("shard job: this task belongs to another job")
        text = self._ask(system, user, json_mode)
        if cpath:
            with LLMClient._log_lock, open(cpath, "a") as f:
                f.write(json.dumps({"key": key, "model": self.model, "text": text}) + "\n")
            self._load_cache()[key] = text
        self._log(system, user, text, time.time() - t0)
        return text

    def _ask(self, system: str, user: str, json_mode: bool) -> str:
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
        return text

    def _log(self, system, user, text, secs, cached: bool = False):
        if not self.log_path:
            return
        rec = {"provider": self.provider, "model": self.model, "temperature": self.temperature, "seed": self.seed,
               "prompt_sha256": sha256_text(system + "\n" + user), "response_sha256": sha256_text(text),
               "seconds": round(secs, 3), "cached": cached, "system": system, "user": user, "response": text}
        with LLMClient._log_lock, open(self.log_path, "a") as f:
            f.write(json.dumps(rec) + "\n")
