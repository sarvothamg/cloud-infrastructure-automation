# Personal AI & Automation Labs (offline prototypes)

Seven distinct demos with one synthetic fixture and reproducible output. No live job applications, accounts, employer data, cloud deployment, or LLM fees. The scoring and planning engines are deterministic; the retrieval demo is extractive, not a hosted generative model.

| Project | Implemented capability | Standalone repository |
|---|---|---|
| AI Job Alert | Rank supplied postings by skills, recency and eligibility status; identify gaps | [ai-job-alert-agent](https://github.com/sarvothamg/ai-job-alert-agent) |
| Infrastructure Operations Advisor | Deduplicate fictional alerts and produce prioritized read-only recommendations | [ai-infra-ops-agent](https://github.com/sarvothamg/ai-infra-ops-agent) |
| Personal AI Assistant | Time-budgeted daily planning of supplied pending tasks | [personal-ai-assistant](https://github.com/sarvothamg/personal-ai-assistant) |
| Secondary Brain | SQLite-backed lexical retrieval with source IDs and no-evidence fallback | [rag-secondary-brain](https://github.com/sarvothamg/rag-secondary-brain) |
| Interview Practice | Mock question bank and transparent keyword rubric (not live interview assistance) | [ai-interview-practice](https://github.com/sarvothamg/ai-interview-practice) |
| Job & Interview Dashboard | Escaped, portable HTML dashboard and JSON evidence | [job-interview-dashboard](https://github.com/sarvothamg/job-interview-dashboard) |
| Kestra Orchestration | Fail-closed Python dry run plus a declarative fail-closed Kestra workflow template | [kestra-orchestration](https://github.com/sarvothamg/kestra-orchestration) |

## Run locally

From the repository root, using Python 3.11+:

```bash
python -m unittest discover -s tests -v
python -m personal_ai_labs examples/personal_ai_lab.json --output /tmp/personal-ai-demo
```

Open the resulting dashboard.html locally and inspect report.json. Demo inputs are fictional. The Kestra YAML uses built-in Fail and Log tasks (default false inputs); consult the [Kestra flow tutorial](https://kestra.io/docs/tutorial/fundamentals) for importing it into a separately authorized local instance. Python tests verify the independent dry-run gating logic, not execution inside Kestra. There is no real job feed, LLM inference, vector search, interview monitoring, or deployment. The modules can be extended with approved providers later, but no external integration is needed for this prototype.

```mermaid
flowchart LR
  A[Fictional JSON] --> B[Offline engines]
  B --> C[Ranked jobs and triage]
  B --> D[SQLite source retrieval]
  B --> E[Planning and mock interview]
  B --> F[Dry-run approval gates]
  C --> G[JSON and HTML]
  D --> G
  E --> G
  F --> G
```
