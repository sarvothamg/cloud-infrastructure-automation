"""Offline, deterministic personal automation labs; no network or credentials."""
import re
import sqlite3
from collections import Counter
from datetime import date
from html import escape

def tokens(value):
    return set(re.findall(r"[a-z0-9][a-z0-9+#.-]*", value.lower()))

def job_alert(jobs, skills, *, today, max_age=2):
    """Rank supplied fictional postings; no applications or scraping."""
    today = date.fromisoformat(today)
    known = {str(s).strip().lower() for s in skills}
    result = []
    for job in jobs:
        age = (today-date.fromisoformat(job["posted"])).days
        if not 0 <= age <= max_age or job.get("eligibility") not in ("confirmed", "unknown"):
            continue
        required = {str(s).strip().lower() for s in job["skills"]}
        if not required:
            continue
        matches = known & required
        result.append({"id":job["id"], "title":job["title"], "score":round(100*len(matches)/len(required)),
            "matched":sorted(matches), "gaps":sorted(required-matches), "age_days":age,
            "next_action":"Review posting" if job["eligibility"]=="confirmed" else "Verify work authorization eligibility"})
    return sorted(result, key=lambda row:(-row["score"],row["age_days"],row["id"]))

def infra_triage(events):
    """Read-only event classification; recommendations never execute commands."""
    rules = {"disk_full":("P1","Inspect usage and approved retention policy"),
             "service_down":("P1","Verify service health and escalation path"),
             "certificate_expiring":("P2","Confirm expiry and schedule approved renewal"),
             "cpu_high":("P2","Check duration and capacity trends")}
    grouped = Counter((str(x["host"]), str(x["event"])) for x in events)
    result=[]
    for (host,event),count in sorted(grouped.items()):
        priority,action=rules.get(event,("P3","Collect more evidence"))
        result.append({"host":host,"event":event,"count":count,"priority":priority,"recommendation":action,"execution":"none"})
    return sorted(result,key=lambda x:(x["priority"],-x["count"],x["host"],x["event"]))

class Notes:
    """SQLite-backed retrieval; extracts original source text; no invented answers."""
    def __init__(self, path=":memory:"):
        self.db=sqlite3.connect(path)
        self.db.execute("create table if not exists notes (id text primary key, title text, body text)")
    def close(self):
        self.db.close()
    def add(self, id, title, body):
        if not all(isinstance(x,str) and x.strip() for x in (id,title,body)):
            raise ValueError("Notes require id, title and body")
        with self.db:
            self.db.execute("insert into notes values (?, ?, ?) on conflict(id) do update set title=excluded.title, body=excluded.body",(id,title,body))
    def query(self, question, limit=3):
        if type(limit) is not int or limit<1: raise ValueError("limit must be positive")
        q=tokens(question)
        hits=[]
        for id,title,body in self.db.execute("select id,title,body from notes"):
            score=len(q & tokens(title+" "+body))
            if score: hits.append({"source":id,"title":title,"excerpt":body,"score":score})
        return sorted(hits,key=lambda x:(-x["score"],x["source"]))[:limit]
    def answer(self, question):
        hits=self.query(question)
        return {"answer":"\n".join(f'[{x["source"]}] {x["excerpt"]}' for x in hits) if hits else "No supporting notes found.", "sources":[x["source"] for x in hits],"mode":"extractive retrieval; no LLM"}

def daily_plan(tasks, today, budget_minutes):
    """Prioritize pending tasks within a time budget, no fabricated completion."""
    if type(budget_minutes) is not int or budget_minutes<0: raise ValueError("invalid budget")
    today=date.fromisoformat(today)
    pending=[t for t in tasks if t["status"]=="pending"]
    if any(type(t["minutes"]) is not int or t["minutes"]<1 or type(t["priority"]) is not int for t in pending):
        raise ValueError("invalid task duration or priority")
    pending.sort(key=lambda t:(date.fromisoformat(t["due"])>today, t["priority"],t["due"],t["id"]))
    chosen=[]; deferred=[]; remaining=budget_minutes
    for task in pending:
        if task["minutes"]<=remaining:
            chosen.append(dict(task)); remaining-=task["minutes"]
        else: deferred.append(dict(task))
    return {"selected":chosen,"deferred":deferred,"minutes_remaining":remaining}

QUESTIONS={
    "linux":{"prompt":"Explain how you would investigate a service that stopped responding.","concepts":["logs","service status","network","rollback"]},
    "automation":{"prompt":"Explain how you would make an automation change safe and repeatable.","concepts":["idempotent","test","approval","rollback"]},
    "network":{"prompt":"Explain what you would check if two lab hosts cannot communicate.","concepts":["routing","firewall","dns","subnet"]}
}
def mock_interview(topic, answer):
    """Practice only; a keyword rubric, not an interviewer or skill certification."""
    q=QUESTIONS[topic]; normalized=answer.lower()
    matched=[c for c in q["concepts"] if re.search(r"\b"+re.escape(c)+r"\b",normalized)]
    return {"question":q["prompt"],"matched":matched,"review_next":[c for c in q["concepts"] if c not in matched],
            "rubric_percent":round(100*len(matched)/len(q["concepts"])), "mode":"mock practice only"}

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

def orchestrate(stages, inputs):
    """A fail-closed dry run: each stage is a named pure local validation."""
    required=("inventory_valid","network_ready","approval_recorded")
    trace=[]
    if tuple(stages)!=required: raise ValueError("unexpected stage sequence")
    for stage in stages:
        passed=inputs.get(stage) is True
        trace.append({"stage":stage,"status":"PASS" if passed else "BLOCKED"})
        if not passed: return {"status":"BLOCKED","trace":trace,"execution":"none"}
    return {"status":"READY_FOR_REVIEW","trace":trace,"execution":"none"}
