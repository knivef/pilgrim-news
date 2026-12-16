#!/usr/bin/env python3
"""Zero-dependency YAML reader/writer for the subset this plugin uses.

Provenance (pilgrim-compose, PS4): copied from pilgrim-research, vendored unchanged from beatpack lib/miniyaml.py (same owner), which was copied unchanged (apart from this note) from hedgehog-perspectives tools/miniyaml.py
(commit ea911fa), written for the same owner; it carries the same terms as that repo. beatpack uses
it as the house reader A; selftest compares it with a second reader (PyYAML, else Ruby Psych).
With BEATPACK_MINIYAML_ONLY=1 the PyYAML shortcut below is skipped, so the house reader is tested.

Why it exists: the system Python on the build machine (3.9) has no PyYAML, and the plugin's tools
(ledger.py, render_view.py, validate.py) must run after a plain `git clone`. `load()` uses PyYAML
when it is importable and falls back to the reader below, so results are the same either way for
the subset below.

Subset: comments, block mappings, block sequences, flow mappings and sequences (nested, may span
lines), plain / "double" / 'single' quoted scalars, `|` and `>` block scalars (with - or + chomp),
`---` document start. No anchors, tags, merge keys, multi-document files or complex keys.
Plain scalars: null/~/empty -> None, true/false -> bool, [+-]digits -> int, decimals -> float,
everything else (dates included) -> str.

    import miniyaml
    data = miniyaml.load(open(path).read())
    open(path, "w").write(miniyaml.dump(data))

CLI: `python3 miniyaml.py file.yaml` prints the parsed document as JSON.
"""
import json
import re
import sys

import os as _os
try:  # prefer the real thing when present
    if _os.environ.get("BEATPACK_MINIYAML_ONLY"):
        raise ImportError
    import yaml as _pyyaml  # type: ignore
except Exception:  # pragma: no cover - depends on the machine
    _pyyaml = None

INT_RE = re.compile(r"^[+-]?\d+$")
FLOAT_RE = re.compile(r"^[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?$")


class YamlError(ValueError):
    pass


# ---------------------------------------------------------------- scalars

def _plain(tok):
    t = tok.strip()
    if t in ("", "~", "null", "Null", "NULL"):
        return None
    if t in ("true", "True", "TRUE"):
        return True
    if t in ("false", "False", "FALSE"):
        return False
    if INT_RE.match(t):
        return int(t)
    if FLOAT_RE.match(t) and any(c in t for c in ".eE"):
        return float(t)
    return t


def _unquote_double(s):
    # s includes the surrounding quotes
    body = s[1:-1]
    out, i = [], 0
    esc = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\", "/": "/", "0": "\0", " ": " "}
    while i < len(body):
        c = body[i]
        if c == "\\" and i + 1 < len(body):
            n = body[i + 1]
            if n == "u" and i + 5 < len(body) + 0 and re.match(r"[0-9a-fA-F]{4}", body[i + 2:i + 6]):
                out.append(chr(int(body[i + 2:i + 6], 16)))
                i += 6
                continue
            out.append(esc.get(n, n))
            i += 2
            continue
        out.append(c)
        i += 1
    return "".join(out)


def _unquote_single(s):
    return s[1:-1].replace("''", "'")


# ------------------------------------------------------------- tokenising

def _strip_comment(line):
    """Remove a trailing ` # comment`, respecting quotes that open at a token start."""
    out = []
    quote = None
    prev = ""  # last non-space char before position
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if quote:
            out.append(c)
            if quote == '"' and c == "\\" and i + 1 < n:
                out.append(line[i + 1])
                i += 2
                continue
            if c == quote:
                if quote == "'" and i + 1 < n and line[i + 1] == "'":
                    out.append("'")
                    i += 2
                    continue
                quote = None
                prev = c
            i += 1
            continue
        if c in "\"'" and (prev == "" or prev in ":-,[{"):
            quote = c
            out.append(c)
            i += 1
            continue
        if c == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(c)
        if c not in " \t":
            prev = c
        i += 1
    return "".join(out).rstrip()


def _find_key_colon(text):
    """Index of the `:` that ends a block-mapping key, or -1. Key may be quoted."""
    if not text:
        return -1
    if text[0] in "\"'":
        q = text[0]
        i = 1
        while i < len(text):
            if q == '"' and text[i] == "\\":
                i += 2
                continue
            if text[i] == q:
                if q == "'" and i + 1 < len(text) and text[i + 1] == "'":
                    i += 2
                    continue
                break
            i += 1
        j = i + 1
        if j < len(text) and text[j] == ":" and (j + 1 == len(text) or text[j + 1] in " \t"):
            return j
        return -1
    if text[0] in "[{":
        return -1
    for i, c in enumerate(text):
        if c == ":" and (i + 1 == len(text) or text[i + 1] in " \t"):
            return i
    return -1


def _parse_key(raw):
    raw = raw.strip()
    if raw and raw[0] == '"':
        return _unquote_double(raw)
    if raw and raw[0] == "'":
        return _unquote_single(raw)
    v = _plain(raw)
    return v if isinstance(v, str) else (raw if v is None else str(raw))


# ------------------------------------------------------------- flow parse

class _Flow:
    def __init__(self, text):
        self.s = text
        self.i = 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t\n":
            self.i += 1

    def value(self):
        self.ws()
        if self.i >= len(self.s):
            raise YamlError("unexpected end of flow value")
        c = self.s[self.i]
        if c == "{":
            return self.mapping()
        if c == "[":
            return self.seq()
        if c in "\"'":
            return self.quoted()
        return self.plain()

    def quoted(self):
        q = self.s[self.i]
        j = self.i + 1
        while j < len(self.s):
            if q == '"' and self.s[j] == "\\":
                j += 2
                continue
            if self.s[j] == q:
                if q == "'" and j + 1 < len(self.s) and self.s[j + 1] == "'":
                    j += 2
                    continue
                break
            j += 1
        if j >= len(self.s):
            raise YamlError("unterminated quoted string in flow value")
        tok = self.s[self.i:j + 1]
        self.i = j + 1
        return _unquote_double(tok) if q == '"' else _unquote_single(tok)

    def plain(self):
        j = self.i
        while j < len(self.s):
            c = self.s[j]
            if c in ",]}":
                break
            if c == ":" and (j + 1 == len(self.s) or self.s[j + 1] in " \t\n,]}"):
                break
            j += 1
        tok = self.s[self.i:j]
        self.i = j
        return _plain(" ".join(tok.split()))

    def mapping(self):
        self.i += 1
        out = {}
        while True:
            self.ws()
            if self.i >= len(self.s):
                raise YamlError("unterminated flow mapping")
            if self.s[self.i] == "}":
                self.i += 1
                return out
            if self.s[self.i] == ",":
                self.i += 1
                continue
            k = self.value()
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == ":":
                self.i += 1
                self.ws()
                if self.i < len(self.s) and self.s[self.i] in ",}":
                    v = None
                else:
                    v = self.value()
            else:
                v = None
            out[k if isinstance(k, str) else str(k)] = v

    def seq(self):
        self.i += 1
        out = []
        while True:
            self.ws()
            if self.i >= len(self.s):
                raise YamlError("unterminated flow sequence")
            if self.s[self.i] == "]":
                self.i += 1
                return out
            if self.s[self.i] == ",":
                self.i += 1
                continue
            out.append(self.value())


def _balanced(text):
    depth, quote, prev = 0, None, ""
    i = 0
    while i < len(text):
        c = text[i]
        if quote:
            if quote == '"' and c == "\\":
                i += 2
                continue
            if c == quote:
                if quote == "'" and i + 1 < len(text) and text[i + 1] == "'":
                    i += 2
                    continue
                quote = None
                prev = c
            i += 1
            continue
        if c in "\"'" and (prev == "" or prev in ":-,[{"):
            quote = c
        elif c in "[{":
            depth += 1
        elif c in "]}":
            depth -= 1
        if c not in " \t":
            prev = c
        i += 1
    return depth <= 0 and quote is None


# ----------------------------------------------------------- block parser

class _Reader:
    def __init__(self, text):
        self.raw = text.replace("\t", "    ").split("\n")
        self.i = 0

    # significant line = non-blank after comment strip
    def _sig(self, idx):
        line = self.raw[idx]
        s = _strip_comment(line)
        if not s.strip() or s.strip() == "---":
            return None
        ind = len(s) - len(s.lstrip(" "))
        return ind, s.strip()

    def peek(self):
        while self.i < len(self.raw):
            r = self._sig(self.i)
            if r is not None:
                return r
            self.i += 1
        return None

    def parse(self):
        r = self.peek()
        if r is None:
            return None
        v = self.node(r[0])
        r = self.peek()
        if r is not None:
            raise YamlError("unexpected content at line %d: %r" % (self.i + 1, r[1]))
        return v

    def node(self, min_indent):
        r = self.peek()
        if r is None or r[0] < min_indent:
            return None
        ind, txt = r
        if txt == "-" or txt.startswith("- "):
            return self.seq(ind)
        if _find_key_colon(txt) >= 0:
            return self.mapping(ind)
        self.i += 1
        return self.inline(txt, ind)

    def inline(self, txt, ind):
        """Value written on one logical line (flow value may continue on later lines)."""
        if txt[0] in "[{":
            while not _balanced(txt):
                if self.i >= len(self.raw):
                    raise YamlError("unterminated flow value")
                nxt = _strip_comment(self.raw[self.i]).strip()
                self.i += 1
                txt += " " + nxt
            return _Flow(txt).value()
        if txt[0] in "\"'":
            while not _balanced(txt):
                if self.i >= len(self.raw):
                    raise YamlError("unterminated quoted value")
                nxt = _strip_comment(self.raw[self.i]).strip()
                self.i += 1
                txt += " " + nxt
            return _Flow(txt).quoted()
        # plain multi-line scalars: join following more-indented non-structural lines
        return _plain(txt)

    def block_scalar(self, style, parent_indent):
        chomp = "-" if "-" in style else ("+" if "+" in style else "")
        lines = []
        block_indent = None
        while self.i < len(self.raw):
            line = self.raw[self.i]
            if line.strip() == "":
                lines.append("")
                self.i += 1
                continue
            ind = len(line) - len(line.lstrip(" "))
            if ind <= parent_indent:
                break
            if block_indent is None:
                block_indent = ind
            lines.append(line[block_indent:] if ind >= block_indent else line.lstrip(" "))
            self.i += 1
        while lines and lines[-1] == "":
            lines.pop()
        if style.startswith("|"):
            text = "\n".join(lines)
        else:
            parts, para = [], []
            for ln in lines:
                if ln == "":
                    parts.append(" ".join(para))
                    para = []
                else:
                    para.append(ln)
            parts.append(" ".join(para))
            text = "\n".join(p for p in parts)
        if chomp != "-":
            text += "\n"
        return text

    def mapping(self, ind):
        out = {}
        while True:
            r = self.peek()
            if r is None or r[0] != ind:
                break
            _, txt = r
            if txt.startswith("- ") or txt == "-":
                break
            c = _find_key_colon(txt)
            if c < 0:
                raise YamlError("expected 'key: value' at line %d: %r" % (self.i + 1, txt))
            key = _parse_key(txt[:c])
            rest = txt[c + 1:].strip()
            self.i += 1
            if rest == "":
                nr = self.peek()
                if nr is not None and nr[0] == ind and (nr[1] == "-" or nr[1].startswith("- ")):
                    val = self.seq(ind)
                elif nr is not None and nr[0] > ind:
                    val = self.node(ind + 1)
                else:
                    val = None
            elif rest[0] in "|>" and re.match(r"^[|>][-+0-9]*$", rest):
                val = self.block_scalar(rest, ind)
            else:
                val = self.inline(rest, ind)
            out[key] = val
        return out

    def seq(self, ind):
        out = []
        while True:
            r = self.peek()
            if r is None or r[0] != ind or not (r[1] == "-" or r[1].startswith("- ")):
                break
            _, txt = r
            rest = txt[1:].lstrip(" ")
            offset = len(txt) - len(rest)  # chars consumed by "- "
            if rest == "":
                self.i += 1
                out.append(self.node(ind + 1))
                continue
            if _find_key_colon(rest) >= 0:
                # nested mapping starting on the dash line: rewrite the line in place
                line = self.raw[self.i]
                lead = len(line) - len(line.lstrip(" "))
                self.raw[self.i] = " " * (lead + offset) + _strip_comment(line).strip()[offset:]
                out.append(self.mapping(lead + offset))
                continue
            self.i += 1
            if rest[0] in "|>" and re.match(r"^[|>][-+0-9]*$", rest):
                out.append(self.block_scalar(rest, ind))
            else:
                out.append(self.inline(rest, ind))
        return out


def load_mini(text):
    return _Reader(text).parse()


def load(text):
    """Parse YAML text. Uses PyYAML if installed, otherwise the built-in reader."""
    if _pyyaml is not None:
        return _pyyaml.safe_load(text)
    return load_mini(text)


def load_file(path):
    with open(path, encoding="utf-8") as f:
        return load(f.read())


# ------------------------------------------------------------------ dump

_SAFE_PLAIN = re.compile(r"^[A-Za-z_][A-Za-z0-9_./ -]*$")


def _scalar(v):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    s = str(v)
    if (_SAFE_PLAIN.match(s) and s.strip() == s and s.lower() not in
            ("null", "true", "false", "yes", "no", "on", "off", "y", "n", "~") and not s.endswith(" -")):
        return s
    return json.dumps(s, ensure_ascii=False)


def _flow_ok(v):
    return all(not isinstance(x, (dict, list)) for x in v)


def dump(obj, indent=0, _top=True):
    """Block-style YAML text that both readers parse back to the same value."""
    pad = " " * indent
    lines = []
    if isinstance(obj, dict):
        if not obj:
            return pad + "{}\n"
        for k, v in obj.items():
            key = _scalar(k) if not isinstance(k, str) or not _SAFE_PLAIN.match(k) else k
            if isinstance(v, dict) and v:
                lines.append("%s%s:" % (pad, key))
                lines.append(dump(v, indent + 2, False).rstrip("\n"))
            elif isinstance(v, list) and v:
                if _flow_ok(v):
                    lines.append("%s%s: [%s]" % (pad, key, ", ".join(_scalar(x) for x in v)))
                else:
                    lines.append("%s%s:" % (pad, key))
                    lines.append(dump(v, indent + 2, False).rstrip("\n"))
            elif isinstance(v, dict):
                lines.append("%s%s: {}" % (pad, key))
            elif isinstance(v, list):
                lines.append("%s%s: []" % (pad, key))
            else:
                lines.append("%s%s: %s" % (pad, key, _scalar(v)))
    elif isinstance(obj, list):
        if not obj:
            return pad + "[]\n"
        for v in obj:
            if isinstance(v, dict) and v:
                sub = dump(v, indent + 2, False).rstrip("\n").split("\n")
                lines.append("%s- %s" % (pad, sub[0].lstrip()))
                lines.extend(sub[1:])
            elif isinstance(v, list):
                lines.append("%s- [%s]" % (pad, ", ".join(_scalar(x) for x in v)) if _flow_ok(v) else pad + "- []")
            else:
                lines.append("%s- %s" % (pad, _scalar(v)))
    else:
        return pad + _scalar(obj) + "\n"
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: miniyaml.py file.yaml")
    print(json.dumps(load_mini(open(sys.argv[1], encoding="utf-8").read()), indent=2, ensure_ascii=False))
