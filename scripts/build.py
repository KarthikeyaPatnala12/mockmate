"""Rebuild mockmate-any-ai.md and chatgpt/mock-interview.zip after editing the skill."""
import pathlib, re, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
skill_dir = root / 'skills/mock-interview'

body = re.sub(r'\A---\n.*?\n---\n', '', (skill_dir / 'SKILL.md').read_text(), flags=re.S)
parts = ["""Follow the instructions below for this whole conversation. They turn you into an interview coach. Start by asking me which role I am preparing for.

Where the instructions name a file such as `references/scoring.md`, use the section of that name further down. Use web search only if you have it; otherwise say your questions are your own. If I paste a block headed "MockMate notes", continue from it.
""", body]
for f in sorted((skill_dir / 'references').glob('*.md')):
    parts.append(f"\n---\nSection: references/{f.name}\n\n{f.read_text()}")
parts.append("\n---\n" + (root / 'NOTICE.md').read_text())
(root / 'mockmate-any-ai.md').write_text('\n'.join(parts))

files = [(f, f.relative_to(skill_dir.parent)) for f in sorted(skill_dir.rglob('*.md'))]
files += [(root / n, pathlib.Path('mock-interview') / n) for n in ('LICENSE', 'NOTICE.md')]
with zipfile.ZipFile(root / 'chatgpt/mock-interview.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for source, name in files:
        z.writestr(zipfile.ZipInfo(name.as_posix()), source.read_bytes(), zipfile.ZIP_DEFLATED)
