# Reproduce and verify

Everything needed is in the repository: see `REPRODUCE.md`.

```bash
sha256sum -c SHA256SUMS.txt                               # every file in the package
python -m rof verify --run-dir outputs/runs/<run id>      # every file in a run
```

Seeds: master 20261028, LLM 20261028, temperature 0, `PYTHONHASHSEED=0`. Models: `qwen2.5:7b-instruct`, `llama3.1:8b`; each run saves the exact weights digest in `manifest.json`.
