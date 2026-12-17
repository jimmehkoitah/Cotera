"""Turns the Omni build specs in data/omni-builds/*.md into one HTML fragment per agent.

Each spec is a "## <agent name>" section: a lead paragraph, a settings table, labelled paragraphs
(Table, First test, See also, Gaps, Status), bullet lists and ```markdown instruction blocks.
Only that subset of Markdown is handled; everything is escaped before any markup is added.
"""
import html
import json
import re
from pathlib import Path

FILES = ('sales', 'cs', 'revops', 'strategy', 'systems')
EDIT = re.compile(r'\[EDIT: ((?:[^\[\]]|\[[^\[\]]*\])*)\]')  # one level of nested [EDIT: ...] allowed
LABEL = re.compile(r'^((?:Table [\w_]+|First test|Measure|See also|Gaps|Status|Rules|Inputs|Output)):\s*')


def inline(text, ids):
    s = html.escape(text, quote=True)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(EDIT, r'<mark class="edit">EDIT: \1</mark>', s)
    s = re.sub(r'\b(A\d\d)\b', lambda m: f'<a href="#/build/{m.group(1)}">{m.group(1)}</a>' if m.group(1) in ids else m.group(0), s)
    return s


def code_block(lines, label):
    body = html.escape('\n'.join(lines), quote=False)
    body = re.sub(EDIT, r'<mark class="edit">[EDIT: \1]</mark>', body)
    title = html.escape(label or 'Instructions')
    return (f'<div class="code"><div class="code-head"><span>{title}</span>'
            f'<button class="copy" type="button">Copy</button></div><pre><code>{body}</code></pre></div>')


def table(rows, ids):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    head, body = cells[0], [r for r in cells[1:] if not all(set(c) <= set('-: ') for c in r)]
    out = '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{inline(c, ids)}</th>' for c in head) + '</tr></thead><tbody>'
    out += ''.join('<tr>' + ''.join(f'<td>{inline(c, ids)}</td>' for c in r) + '</tr>' for r in body)
    return out + '</tbody></table></div>'


def paragraph(text, ids):
    m = LABEL.match(text)
    if m:
        return f'<p><strong>{html.escape(m.group(1))}:</strong> {inline(text[m.end():], ids)}</p>'
    return f'<p>{inline(text, ids)}</p>'


def render(lines, ids):
    out, i, para = [], 0, []
    last_label = None

    def flush():
        nonlocal last_label
        if para:
            text = ' '.join(para)
            nxt = next((l for l in lines[i:] if l.strip()), '')
            if text.endswith(':') and nxt.startswith('```') and len(text) < 200:
                last_label = text[:-1]  # e.g. "Instructions, <agent name>:" or "Skill text:" heads the block that follows
            else:
                # a lead-in that isn't a bare label still names the block: "Ledger block, paste into..." -> "Ledger block"
                head = re.split(r'[,.:;]', text, maxsplit=1)[0]
                last_label = head if nxt.startswith('```') and len(head) <= 40 else None
                out.append(paragraph(text, ids))
            para.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            flush()
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'):
                j += 1
            label = last_label
            out.append(code_block(lines[i + 1:j], label))
            last_label, i = None, j + 1
            continue
        if line.startswith('|'):
            flush()
            j = i
            while j < len(lines) and lines[j].startswith('|'):
                j += 1
            out.append(table(lines[i:j], ids))
            i = j
            continue
        m = re.match(r'^(\s*)([-*]|\d+\.) (.*)', line)
        if m:
            flush()
            tag = 'ol' if m.group(2)[0].isdigit() else 'ul'
            items = []
            while i < len(lines):
                m = re.match(r'^\s*(?:[-*]|\d+\.) (.*)', lines[i])
                if m:
                    items.append(m.group(1))
                elif lines[i].strip() and items and lines[i].startswith('  '):
                    items[-1] += ' ' + lines[i].strip()
                else:
                    break
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(t, ids)}</li>' for t in items) + f'</{tag}>')
            continue
        if not line.strip():
            flush()
        else:
            para.append(line.strip())
        i += 1
    flush()
    return '\n'.join(out)


def load(folder: Path, ids):
    """Returns {agent id: {name, status, needs, build, team, html}} for every spec, checked against the index."""
    index = json.loads((folder / 'index.json').read_text())
    by_name = {v['name']: k for k, v in index.items()}
    builds = {}
    for team in FILES:
        text = (folder / f'{team}.md').read_text()
        for chunk in re.split(r'^## ', text, flags=re.M)[1:]:
            name, _, body = chunk.partition('\n')
            name = name.strip()
            aid = by_name.get(name)
            assert aid, f'omni-builds/{team}.md: "{name}" is not in index.json'
            assert aid not in builds, f'omni-builds: {aid} appears twice'
            meta = index[aid]
            builds[aid] = {'id': aid, 'name': name, 'status': meta['status'], 'needs': meta['needs'],
                           'build': meta['omni_build'], 'agents': meta['omni_agent_names'],
                           'html': render(body.strip('\n').split('\n'), ids - {aid})}  # no link to the page itself
    missing = set(index) - set(builds)
    assert not missing, f'omni-builds: no spec for {sorted(missing)}'
    return builds
