"""Send a single isolated text task to the local Strata model. Never run its output."""
import json
import sys
import tomllib
import urllib.request
from pathlib import Path
from urllib.parse import urlparse


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("worker", "visual"):
        raise SystemExit("Usage: python .codex/strata.py worker|visual TASK.txt")
    cfg = tomllib.loads((Path.home()/".codex/config.toml").read_text("utf-8-sig"))
    profile = tomllib.loads((Path.home()/".codex/shanghai_qwen.config.toml").read_text("utf-8-sig"))
    endpoint = cfg["model_providers"][profile["model_provider"]]["base_url"].rstrip("/")
    if urlparse(endpoint).hostname != "127.0.0.1":
        raise SystemExit("Local Strata endpoint required")
    model = profile["model"]
    class LocalOnly(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args):
            return None
    local = urllib.request.build_opener(urllib.request.ProxyHandler({}), LocalOnly())
    with local.open(endpoint + "/models", timeout=4) as response:
        models = json.load(response)["data"]
    if not any(item["id"] == model and item.get("owned_by") == "strata" for item in models):
        raise SystemExit("Expected Strata model unavailable")
    role = "Write the requested isolated JS/CSS module only." if sys.argv[1] == "worker" else "Audit supplied DOM measurements and CSS. Report reproducible defects only."
    body = {"model": model, "messages": [
        {"role": "system", "content": role + " /no_think"},
        {"role": "user", "content": Path(sys.argv[2]).read_text("utf-8-sig")}],
        "temperature": 0.2, "max_tokens": 3200,
        "chat_template_kwargs": {"enable_thinking": False}}
    request = urllib.request.Request(endpoint + "/chat/completions",
        json.dumps(body).encode(), {"Content-Type": "application/json"})
    with local.open(request, timeout=180) as response:
        choice = json.load(response)["choices"][0]
    if choice["finish_reason"] != "stop" or not choice["message"]["content"]:
        raise SystemExit("Incomplete response")
    sys.stdout.buffer.write(choice["message"]["content"].encode("utf-8"))


if __name__ == "__main__":
    main()
