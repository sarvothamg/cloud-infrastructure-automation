import copy, json, unittest
from pathlib import Path
from personal_ai_labs.core import *
from personal_ai_labs.__main__ import run
DATA=json.loads(Path("examples/personal_ai_lab.json").read_text())
class TestLabs(unittest.TestCase):
    def test_job_rank(self):
        x=job_alert(DATA["jobs"],DATA["skills"],today=DATA["today"])
        self.assertEqual([j["id"] for j in x],["job-002","job-001"])
        self.assertEqual(x[1]["gaps"],["kubernetes"])
    def test_future_job(self):
        j=dict(DATA["jobs"][0],posted="2026-01-16")
        self.assertEqual(job_alert([j],[],today=DATA["today"]),[])
    def test_unknown_eligibility(self):
        self.assertIn("Verify",job_alert(DATA["jobs"],DATA["skills"],today=DATA["today"])[1]["next_action"])
    def test_triage(self):
        t=infra_triage(DATA["events"]);self.assertEqual(t[0]["count"],2);self.assertTrue(all(x["execution"]=="none" for x in t))
    def test_unknown_triage(self):
        self.assertEqual(infra_triage([{"host":"lab","event":"unknown"}])[0]["priority"],"P3")
    def test_notes(self):
        n=Notes()
        try:
            n.add("1","TLS","Use certificate validation")
            self.assertEqual(n.answer("certificate")["sources"],["1"])
            self.assertEqual(n.answer("unknown")["sources"],[])
        finally:n.close()
    def test_notes_update(self):
        n=Notes()
        try:
            n.add("1","old","old");n.add("1","new","new")
            self.assertEqual(n.query("old"),[]);self.assertEqual(len(n.query("new")),1)
        finally:n.close()
    def test_plan(self):
        p=daily_plan(DATA["tasks"],DATA["today"],50)
        self.assertEqual([x["id"] for x in p["selected"]],["T1","T3"])
        self.assertEqual(p["minutes_remaining"],5)
    def test_zero_budget(self):self.assertEqual(daily_plan(DATA["tasks"],DATA["today"],0)["selected"],[])
    def test_mock(self):
        m=mock_interview("automation","test approval rollback")
        self.assertEqual(m["rubric_percent"],75)
    def test_dashboard_escape(self):
        h=dashboard([{"title":"<script>","score":5,"next_action":"review"}],[],[])
        self.assertIn("&lt;script&gt;",h);self.assertNotIn("<script>",h)
    def test_blocked(self):
        o=orchestrate(["inventory_valid","network_ready","approval_recorded"],DATA["gates"])
        self.assertEqual(o["status"],"BLOCKED");self.assertEqual(o["execution"],"none")
    def test_ready(self):
        o=orchestrate(["inventory_valid","network_ready","approval_recorded"],dict(DATA["gates"],approval_recorded=True))
        self.assertEqual(o["status"],"READY_FOR_REVIEW")
    def test_fail_closed(self):
        self.assertEqual(len(orchestrate(["inventory_valid","network_ready","approval_recorded"],{})["trace"]),1)
    def test_full_demo(self):
        original=copy.deepcopy(DATA);report=run(DATA)
        self.assertEqual(DATA,original);self.assertIn("dashboard_html",report)
if __name__=="__main__":unittest.main()
