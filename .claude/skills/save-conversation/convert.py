#!/usr/bin/env python3
"""Turn a Claude Code session transcript (.jsonl) into a readable markdown file.

Usage: convert.py [session.jsonl] [output_dir]
Without arguments it uses the most recently modified session for this repository
and writes into ./conversations.

Kept: what the user typed, what Claude said, and a one-line note per tool call.
Left out: tool output, hidden reasoning, system messages, and background-agent chatter.
Email addresses and access tokens are replaced with placeholders.
"""
import json, re, sys, pathlib, datetime

def find_session():
    proj = pathlib.Path.home() / ".claude" / "projects" / str(pathlib.Path.cwd()).replace("/", "-")
    files = sorted(proj.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if not files:
        sys.exit(f"No session transcripts found in {proj}")
    return files[-1]

REDACT = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[email]"),
    (re.compile(r"\b(gh[opsu]_|sk-|xox[bp]-)[A-Za-z0-9_-]{10,}"), "[token]"),
]
def clean(s):
    for rx, rep in REDACT:
        s = rx.sub(rep, s)
    return s

SKIP_PREFIX = ("<system-reminder", "[SYSTEM NOTIFICATION", "<task-notification", "<local-command",
               "<command-name", "[Subagent hand-back]", "Caveat:")

SKIP_ANYWHERE = ("<agent-message", "[Subagent hand-back]", "[SYSTEM NOTIFICATION", "<task-notification")

def text_of(content):
    """Return (text, had_image) for a message's content."""
    if isinstance(content, str):
        return content, False
    parts, img = [], False
    for b in content:
        if b.get("type") == "text":
            parts.append(b["text"])
        elif b.get("type") == "image":
            img = True
    return "\n".join(parts), img

def tool_note(b):
    i, name = b.get("input", {}), b.get("name", "tool")
    if name == "Bash":
        return f"ran a shell command: `{i.get('description') or i.get('command','')[:80]}`"
    if name in ("Write", "Edit", "Read"):
        return f"{name.lower()}: `{i.get('file_path','')}`"
    if name == "Agent":
        return f"started a background agent: {i.get('description','')}"
    if name == "Artifact":
        return f"artifact action: {i.get('action','publish')}"
    return f"used the {name} tool"

def main():
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else find_session()
    outdir = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path("conversations")
    outdir.mkdir(exist_ok=True)
    title, first_ts, out = "conversation", None, []
    for line in src.open():
        d = json.loads(line)
        t = d.get("type")
        if t == "ai-title":
            title = d.get("aiTitle") or d.get("title") or title
        if t not in ("user", "assistant"):
            continue
        first_ts = first_ts or d.get("timestamp")
        m = d.get("message", {})
        content = m.get("content", "")
        if t == "user":
            if isinstance(content, list) and any(b.get("type") == "tool_result" for b in content):
                continue
            text, img = text_of(content)
            text = text.strip()
            if not text or text.startswith(SKIP_PREFIX) or any(k in text for k in SKIP_ANYWHERE):
                continue
            if img:
                text += "\n\n_(an image was attached)_"
            out.append(f"## You\n\n{clean(text)}\n")
        else:
            if isinstance(content, str):
                content = [{"type": "text", "text": content}]
            chunks = []
            for b in content:
                if b.get("type") == "text" and b["text"].strip():
                    chunks.append(b["text"].strip())
                elif b.get("type") == "tool_use":
                    chunks.append(f"> _Claude {tool_note(b)}_")
            if chunks:
                out.append("## Claude\n\n" + clean("\n\n".join(chunks)) + "\n")
    date = (first_ts or datetime.date.today().isoformat())[:10]
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:50] or "conversation"
    dest = outdir / f"{date}-{slug}.md"
    header = (f"# {title}\n\n_Saved from a Claude Code session on {date}. Tool output and hidden reasoning are left out; "
              f"emails and tokens are redacted._\n\n---\n\n")
    dest.write_text(header + "\n".join(out))
    print(dest)

main()
