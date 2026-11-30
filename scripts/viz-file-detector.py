#!/usr/bin/env python3
"""PostToolUse hook: detect when a chart-producing file is written and nudge
toward running the DataInk visualization-review skill.

Receives the Claude Code hook payload on stdin (JSON with tool_name and
tool_input). If the written/edited file is code that uses a charting library,
emits additionalContext suggesting a P0 review. Nudges at most once per file
per session — repeated edits to the same chart stay silent. Always exits 0 —
a detector must never block the session.
"""
import json
import os
import re
import sys
import tempfile

CODE_EXTENSIONS = (
    ".py", ".ipynb", ".r", ".rmd", ".qmd", ".jl",
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".svelte", ".vue",
    ".html", ".htm", ".json",
)

# Dependency manifests and vendored code mention chart libraries without
# drawing anything; nudging on them is noise.
SKIP_NAMES = ("package.json", "package-lock.json", "tsconfig.json", "composer.json")
SKIP_DIRS = ("/node_modules/", "/site-packages/", "/.venv/", "/dist/", "/build/")

# Signatures of code that renders a chart. Bare <svg viewBox> is deliberately
# absent: inline icons would trigger it in nearly every front-end file.
SIGNATURES = re.compile(
    r"matplotlib|pyplot|seaborn|plotly|altair|bokeh|vega|echarts|highcharts"
    r"|recharts|chart\.js|chartjs|nivo|visx|ggplot|plotnine|d3\.(select|scale|axis)",
    re.IGNORECASE,
)
# A .json file is only a chart if it is a Vega/Vega-Lite spec.
VEGA_SPEC = re.compile(r"vega\.github\.io/schema|\"mark\"\s*:", re.IGNORECASE)


def already_nudged(session_id: str, file_path: str) -> bool:
    """Record the nudge in a per-session temp file; True if already sent."""
    safe = re.sub(r"[^A-Za-z0-9_-]", "", session_id)[:64] or "unknown"
    state = os.path.join(tempfile.gettempdir(), f"dataink-viz-nudged-{safe}.txt")
    try:
        with open(state, encoding="utf-8") as f:
            if file_path in f.read().splitlines():
                return True
    except OSError:
        pass
    try:
        with open(state, "a", encoding="utf-8") as f:
            f.write(file_path + "\n")
    except OSError:
        pass  # can't record: still nudge rather than stay silent
    return False


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return

    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or ""
    lowered = file_path.lower()
    if not lowered.endswith(CODE_EXTENSIONS):
        return
    if lowered.rsplit("/", 1)[-1] in SKIP_NAMES or any(d in lowered for d in SKIP_DIRS):
        return

    # Prefer the just-written content from the payload; fall back to disk.
    text = tool_input.get("content") or tool_input.get("new_string") or ""
    if not text:
        try:
            with open(file_path, encoding="utf-8", errors="ignore") as f:
                text = f.read(200_000)
        except OSError:
            return

    pattern = VEGA_SPEC if lowered.endswith(".json") else SIGNATURES
    if not pattern.search(text):
        return

    if already_nudged(str(payload.get("session_id") or ""), file_path):
        return

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": (
                f"{file_path} appears to render a data visualization. Before "
                "finishing, run the dataink visualization-review skill on it "
                "(P0 checks at minimum: chart-task fit, scales, color-only "
                "encoding, WCAG contrast via scripts/check_contrast.py, alt text)."
            ),
        }
    }))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
