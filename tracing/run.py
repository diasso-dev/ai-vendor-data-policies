# /// script
# requires-python = ">=3.11"
# dependencies = ["zstandard"]
# ///
"""Does an LLM tracing tool send your prompt? Runs each one against a fake server on your machine and looks.

  uv run run.py                  all tools, Python and JavaScript (needs uv and node)
  uv run run.py python/langfuse  just one
"""
import os, pathlib, shutil, subprocess, sys, tempfile, threading
import server

HERE = pathlib.Path(__file__).resolve().parent
OTEL = "@opentelemetry/sdk-node @opentelemetry/api @opentelemetry/core @opentelemetry/sdk-trace-base @opentelemetry/exporter-trace-otlp-proto @opentelemetry/exporter-trace-otlp-http"
TRUE = os.environ.get("TRUE", "true")  # TRUE=True or TRUE=1 to see which spellings a tool takes
HIDE = lambda p: {f"{p}_HIDE_INPUTS": TRUE, f"{p}_HIDE_OUTPUTS": TRUE}
# name: (packages, environment for the "off" run). Tools without an entry there are switched off in their script (OFF=1).
TOOLS = {
    "python/langfuse": ("langfuse", {}),
    "python/langsmith": ("langsmith", HIDE("LANGSMITH")),
    "python/sentry": ("sentry-sdk", {}),
    "python/posthog": ("posthog", {}),
    "python/braintrust": ("braintrust", {}),
    "python/opik": ("opik", {}),
    "python/phoenix": ("openinference-instrumentation-openai arize-phoenix-otel", HIDE("OPENINFERENCE")),
    "python/traceloop": ("traceloop-sdk", {"TRACELOOP_TRACE_CONTENT": "false"}),
    "python/logfire": ("logfire", {}),  # instrument_openai() has no switch, so both runs are the same
    # OpenTelemetry is the other way round: off by default, and this turns it on
    "python/otel": ("opentelemetry-instrumentation-openai-v2 httpx opentelemetry-util-genai==0.4b0 opentelemetry-sdk opentelemetry-exporter-otlp-proto-http",
                    {"OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT": "true"}),
    "javascript/langfuse": ("@langfuse/otel @langfuse/openai @langfuse/tracing " + OTEL, {}),
    "javascript/langsmith": ("langsmith", HIDE("LANGSMITH")),
    "javascript/sentry": ("@sentry/node", {}),
    "javascript/posthog": ("@posthog/ai posthog-node", {}),
    "javascript/braintrust": ("braintrust zod", {}),
    "javascript/opik": ("opik opik-openai zod", {}),  # no switch in JavaScript
    "javascript/phoenix": ("@arizeai/openinference-instrumentation-openai " + OTEL, HIDE("OPENINFERENCE")),
    "javascript/traceloop": ("@traceloop/node-server-sdk", {"TRACELOOP_TRACE_CONTENT": "false"}),
}


def run(name, tmp):
    lang, tool = name.split("/")
    packages, off_env = TOOLS[name]
    packages = packages.split() + ["openai"]
    if lang == "python":
        cmd = ["uv", "run", "-q", "--no-project", "--python", "3.12", *[x for p in packages for x in ("--with", p)], "python", str(HERE / "python" / f"t_{tool}.py")]
        ver = subprocess.run([*cmd[:-1], "-c", f"import importlib.metadata as m; print(m.version('{packages[0]}'))"], capture_output=True, text=True).stdout.strip()
    else:
        d = tmp / tool
        d.mkdir()
        shutil.copy(HERE / "javascript" / "common.js", d)
        shutil.copy(HERE / "javascript" / f"{tool}.js", d / "t.js")
        (d / "package.json").write_text("{}")
        subprocess.run(["npm", "install", "--ignore-scripts", "--no-audit", "--no-fund", "--legacy-peer-deps", "--silent", *packages], cwd=d, check=True)
        cmd = ["node", str(d / "t.js")]
        import json
        ver = json.loads((d / "node_modules" / packages[0] / "package.json").read_text())["version"]
    out = []
    for off in (False, True):
        seen = []
        srv = server.make(seen)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_port}"
        env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TEMP", "TMP") if k in os.environ}  # none of your keys
        env |= {"HOME": str(tmp), "UV_CACHE_DIR": subprocess.run(["uv", "cache", "dir"], capture_output=True, text=True).stdout.strip(),
                "UV_PYTHON_INSTALL_DIR": subprocess.run(["uv", "python", "dir"], capture_output=True, text=True).stdout.strip(),
                "BASE": base, "OFF": str(int(off)), "LANGSMITH_TRACING": "true", "LANGSMITH_ENDPOINT": base, "LANGSMITH_API_KEY": "k",
                "OPIK_URL_OVERRIDE": base + "/api", "OPIK_API_KEY": "k", "OPIK_WORKSPACE": "w", "BRAINTRUST_API_URL": base, "TRACELOOP_TELEMETRY": "false"}
        p = subprocess.run(cmd, env=env | (off_env if off else {}), capture_output=True, text=True, timeout=300)
        srv.shutdown()
        # a crash or an empty run is not a "no"
        if p.returncode or not seen or any(s["unreadable"] for s in seen):
            out.append("FAILED")
            print(p.stderr[-800:], file=sys.stderr)
        else:
            out.append("sent" if any(s["prompt"] or s["answer"] for s in seen) else "not sent")
    return f"| {name} | `{packages[0]}` {ver} | {out[0]} | {out[1]} |"


if __name__ == "__main__":
    print("| Tool | Version | Prompt, default settings | Prompt, with the setting |\n|---|---|---|---|")
    with tempfile.TemporaryDirectory() as t:
        for name in sys.argv[1:] or TOOLS:
            print(run(name, pathlib.Path(t)), flush=True)
