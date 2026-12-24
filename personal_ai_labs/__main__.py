"""Run fictional offline demos and emit a portable HTML dashboard."""
import argparse, json
from pathlib import Path
from .core import job_alert, infra_triage, Notes, daily_plan, mock_interview, dashboard, orchestrate

def run(data):
    jobs=job_alert(data["jobs"],data["skills"],today=data["today"])
    tasks=daily_plan(data["tasks"],data["today"],data["budget_minutes"])
    notes=Notes()
    try:
        for note in data["notes"]: notes.add(**note)
        answer=notes.answer(data["question"])
    finally: notes.close()
    return {"job_alert":jobs,"infra_triage":infra_triage(data["events"]),"daily_plan":tasks,"retrieval":answer,
            "interview_practice":mock_interview(data["practice"]["topic"],data["practice"]["answer"]),
            "orchestration":orchestrate(["inventory_valid","network_ready","approval_recorded"],data["gates"]),
            "dashboard_html":dashboard(jobs,tasks["selected"],data["interviews"])}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data=json.loads(a.input.read_text(encoding="utf-8"))
    result=run(data); html=result.pop("dashboard_html")
    a.output.mkdir(parents=True,exist_ok=True)
    (a.output/"report.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    (a.output/"dashboard.html").write_text(html,encoding="utf-8")
    print("Generated report.json and dashboard.html")
if __name__=="__main__":main()
