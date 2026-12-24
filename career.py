"""Render a private, read-only career snapshot. No provider credentials or write access."""
import argparse
import json
import re
from html import escape
from urllib.parse import urlsplit
from pathlib import Path

def safe_link(value):
    if not isinstance(value, str): return ""
    try:
        parts = urlsplit(value)
        return value if parts.scheme == "https" and parts.hostname and not parts.username and not parts.password else ""
    except ValueError:
        return ""

def fit(job, skills):
    # Only literal keyword evidence in supplied description/title; not a predicted hiring probability.
    text = str(job.get("title", "")) + " " + str(job.get("description", ""))
    return [s for s in skills if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", text, re.I)]

def render(data):
    def e(x): return escape(str(x), quote=True)
    def link(url, label):
        return '<a href="' + e(safe_link(url)) + '" target="_blank" rel="noopener noreferrer">' + e(label) + "</a>" if safe_link(url) else e(label)
    def table(headers, rows, empty="No matching records returned."):
        if not rows: return '<p class="empty">'+e(empty)+'</p>'
        return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+e(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    jobs = []
    seen = set()
    skills = data.get("skills", [])
    for job in data.get("jobs", []):
        key = (job.get("company","").casefold(),job.get("title","").casefold())
        if key in seen: continue
        seen.add(key)
        jobs.append((job,fit(job,skills)))
    jobs.sort(key=lambda item:(len(item[1]), item[0].get("posted","")), reverse=True)
    rows = [[e(j.get("company","")),link(j.get("url"),j.get("title","")),e(j.get("location","")),e(j.get("posted","")),e(", ".join(matches) or "No keyword evidence in supplied excerpt"),e(j.get("eligibility","Not verified")),e("Review full posting; confirm sponsorship/C2C before applying")] for j,matches in jobs]
    mail = [[e(m.get("date","")),link(m.get("url"),m.get("subject","")),e(m.get("status","Review"))] for m in data.get("mail",[])]
    events = [[e(m.get("start","")),link(m.get("url"),m.get("title","")),e(m.get("status","Scheduled"))] for m in data.get("interviews",[])]
    followups = [[e(m.get("company","")),e(m.get("role","")),e(m.get("status","Unknown")),e(m.get("next_action","Review"))] for m in data.get("applications",[])]
    sources = [[e(k),e(v)] for k,v in data.get("sources",{}).items()]
    html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="no-referrer"><title>Career Search Dashboard</title>
<style>*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#172736;background:#f3f6f9}main{max-width:1320px;margin:auto;padding:28px}header{background:#15354d;color:white;border-radius:16px;padding:24px;margin-bottom:20px}h1{font-size:clamp(1.6rem,4vw,2.4rem);margin:0}h2{margin:0 0 12px;font-size:1.2rem}p{margin:8px 0}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;margin-bottom:20px}.stat,section{background:white;border:1px solid #dce4eb;border-radius:12px;padding:18px}.num{font-size:1.8rem;font-weight:700}section{margin-bottom:14px}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:12px;border-bottom:1px solid #e1e8ef;vertical-align:top}th{color:#425c70;background:#f2f6fa;white-space:nowrap}a{color:#125c91}input{border:1px solid #a9baca;border-radius:8px;padding:10px;font:inherit;width:min(100%,420px);margin:8px 0 16px}small,.empty{color:#526779}footer{font-size:14px;color:#526779} @media(max-width:650px){main{padding:12px}header{padding:18px}}</style></head><body><main>"""
    html += '<header><h1>Career Search Dashboard</h1><p>Snapshot: '+e(data.get("as_of","Unknown"))+'</p><p>'+e(data.get("mode","Local snapshot"))+' · Private data stays outside public GitHub.</p></header>'
    html += '<div class="stats">'+''.join('<div class="stat"><div class="num">'+str(num)+'</div>'+e(label)+'</div>' for label,num in [('Job leads',len(rows)),('Recruitment messages',len(mail)),('Interview records',len(events)),('Tracked applications',len(followups))])+'</div>'
    html += '<section><h2>Applications & follow-ups</h2>'+table(["Company","Role","Status","Next step"],followups)+'</section>'
    html += '<section id="jobs"><h2>Job opportunities</h2><p>Keyword overlap is only screening evidence, not a match probability. Sponsorship is unverified unless explicitly confirmed.</p><label for="q">Filter jobs</label><br><input id="q" type="search" placeholder="Company, role or skill">'+table(["Company","Role","Location","Posted","Matched terms","Eligibility","Next step"],rows)+'</section>'
    html += '<section><h2>Recruitment inbox</h2>'+table(["Date","Subject","Status"],mail)+'</section><section><h2>Interview calendar</h2>'+table(["Start","Event","Status"],events,"No matching interview events returned by the bounded search.")+'</section>'
    html += '<section><h2>Source status</h2>'+table(["Source","Last check"],sources)+'</section><section><h2>Application checklist</h2><ul><li>Verify full job requirements and posting is open.</li><li>Confirm H-1B sponsorship or C2C eligibility directly with employer.</li><li>Tailor truthful resume, review screening questions and approve submission.</li><li>Mark Applied only after verified confirmation.</li></ul></section><footer>Read-only snapshot. No emails sent, calendar changes made, or applications submitted by this renderer.</footer>'
    html += "<script>const q=document.getElementById('q');q.addEventListener('input',()=>{for(const r of document.querySelectorAll('#jobs tbody tr'))r.hidden=!r.textContent.toLowerCase().includes(q.value.toLowerCase())});</script></main></body></html>"
    return html

def main():
    p=argparse.ArgumentParser(description="Render a career snapshot from a trusted private connector export.")
    p.add_argument("input",type=Path)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    args.output.write_text(render(json.loads(args.input.read_text(encoding="utf-8"))),encoding="utf-8")
if __name__=="__main__":main()
