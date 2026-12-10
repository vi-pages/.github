"""Regenerate the site table in profile/README.md from the org's Pages-enabled repos."""
import json
import os
import re
import subprocess

ORG = os.environ.get("ORG", "vi-pages")
README = "profile/README.md"

raw = subprocess.run(
    ["gh", "api", "--paginate", f"orgs/{ORG}/repos?type=public&per_page=100", "--jq", ".[]"],
    check=True, capture_output=True, text=True,
).stdout
repos = [json.loads(line) for line in raw.splitlines() if line.strip()]

sites = [
    r for r in repos
    if r.get("has_pages") and not r.get("archived") and not r["name"].startswith(".")
]
sites.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)


def cell(text):
    return (text or "-").replace("|", "\\|").replace("\n", " ")


rows = [
    "| 사이트 | 설명 | 분류 | 최근 갱신 | 레포 |",
    "|---|---|---|---|---|",
]
for r in sites:
    url = r.get("homepage") or f"https://{ORG}.github.io/{r['name']}/"
    topic = (r.get("topics") or ["-"])[0]
    rows.append(
        f"| [{r['name']}]({url}) | {cell(r.get('description'))} | {topic} | "
        f"{(r.get('pushed_at') or '')[:10] or '-'} | [보기]({r['html_url']}) |"
    )
if not sites:
    rows.append("| - | 아직 없음 | - | - | - |")

text = open(README, encoding="utf-8").read()
new = re.sub(
    r"(<!-- SITES:START -->\n).*?(\n<!-- SITES:END -->)",
    lambda m: m.group(1) + "\n".join(rows) + m.group(2),
    text, flags=re.S,
)
if new != text:
    open(README, "w", encoding="utf-8", newline="\n").write(new)
    print(f"updated: {len(sites)} site(s)")
else:
    print("no change")
