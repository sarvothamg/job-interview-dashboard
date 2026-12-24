"""Standalone fictional offline personal lab."""
from html import escape
def dashboard(jobs, tasks, interviews):
    """Return portable HTML; escape every user-supplied field."""
    def cell(value):return "<td>"+escape(str(value))+"</td>"
    def table(title, headers, rows):
        return "<section><h2>"+escape(title)+"</h2><table><thead><tr>"+"".join("<th>"+escape(h)+"</th>" for h in headers)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(cell(v) for v in row)+"</tr>" for row in rows)+"</tbody></table></section>"
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Personal lab dashboard</title>'
        '<style>body{font:16px system-ui;background:#f4f6f9;color:#172638;max-width:1000px;margin:32px auto;padding:0 20px}h1{font-size:2rem}section{background:white;padding:18px;margin:18px 0;border-radius:12px;overflow:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px;border-bottom:1px solid #dbe2e8}th{color:#45627b}p{color:#45627b}</style><h1>Career &amp; learning dashboard</h1><p>Fictional offline lab data. No external integrations.</p>'
        +table("Job shortlist",["Role","Match","Next step"],[(j["title"],str(j["score"])+"%",j["next_action"]) for j in jobs])
        +table("Daily plan",["Task","Due","Minutes"],[(t["title"],t["due"],t["minutes"]) for t in tasks])
        +table("Mock interviews",["Topic","Status"],[(i["topic"],i["status"]) for i in interviews])+"</html>")
