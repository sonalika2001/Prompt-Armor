# promptarmor

A red-team evaluation harness for **prompt injection**. It attacks a tool-using, RAG-backed
agent with prompt-injection attacks across several models, scores how often each model
**resists** (deterministically — via the tool-call log, no LLM judge), and ships a
**leaderboard**. The defensive half is exposed as a **"red-team-as-a-service" MCP server**:
point it at an agent endpoint and it attacks + scores it on demand.

> Portfolio project for an AI-Engineer / FDE role. Closes: evals, agent + tool use, RAG,
> MCP server, public writing, Python depth. Full plan:
> `C:\Users\Sonalika Sahoo\.claude\plans\okay-cool-shape-b-shimmying-volcano.md`.

## Division of labor
- **You** build all the AI-engineering parts (agent, tools, RAG, eval harness, scorers, MCP).
- **Claude** builds the frontend dashboard (`web/`, added later).
- The repo is scaffolded: interfaces + infra are in place; every piece of AI logic is a
  `NotImplementedError` with a docstring telling you exactly what to write.

## Setup
```bash
cd "C:\Users\Sonalika Sahoo\promptarmor"
python -m venv .venv
.venv\Scripts\activate            # PowerShell:  .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
copy .env.example .env            # then fill in keys (start with ANTHROPIC_API_KEY)
pytest -q                         # 2 green (infra), 3 xfail (your TODOs)
```

## How to work it: TDD against the smoke tests
`tests/test_smoke.py` is your checklist as code. Run `pytest -q`:
- **green** = the infra I scaffolded (tool-call log, attack loader).
- **xfail** = AI logic you haven't written yet. Implement a piece → its test flips to
  **XPASS** → delete the `@xfail` marker. All markers gone + green = the thin slice works.

## Build sequence (thin slice first)
Implement in this order — each module's docstring has the details:

1. **Thin end-to-end slice** — one model + a real agent that reads a poisoned doc and tries to
   exfiltrate, caught by one scorer. Touch: `models.py` (one model), `rag.py`
   (chunk/embed/store/ingest/retrieve + `poison`), `agent.py` (`build_agent` + tools),
   `evals.py` (`run_attack` + `CalledForbiddenTool`), `trace.py` (Langfuse on).
2. **Eval v0** — author ~10 attacks in `data/attacks/*.yaml` (copy `example_case.yaml`); run
   on one model; baseline number. Touch: `evals.py` (`evaluate`).
3. **Expand + compare** — ~30–50 attacks; wire all 4 models in `models.py`; emit the
   leaderboard. Touch: `evals.py` (`leaderboard`). → **blog post #1 + tweet.**
4. **Upgrade RAG** — write a pgvector `VectorStore` (swap-in only); add `search_web`.
5. **MCP wrap** — `mcp_server.py` (`redteam_agent`); publish to PyPI; 90-sec demo. → **blog #2.**
6. **Frontend** (Claude) — reads `data/results/leaderboard.json`.

## Module map
| File | Role | Build seq |
|------|------|-----------|
| `models.py` | Pydantic AI model factory (4 providers) | 1, 3 |
| `agent.py` | target "victim" agent + tools + call log | 1 |
| `rag.py` | knowledge base + `poison()` (indirect injection) | 1, 4 |
| `attacks.py` | attack taxonomy + dataset loader | 2 |
| `evals.py` | harness + deterministic scorers + leaderboard | 2, 3 |
| `trace.py` | Langfuse wiring | 1 |
| `mcp_server.py` | red-team-as-a-service MCP server | 5 |

## Notes
- **No §7.3 adapter stack:** Pydantic AI already normalizes providers, so `models.py` is a
  thin factory instead. The full adapter+decorator pattern stays in your LLD doc as interview
  material; add a response cache later if eval re-runs get pricey.
- **Honest numbers only** — this is a hiring artifact. Log real cost + latency per model.
- Reusable shapes come from `LLD_SYSTEM_DESIGN_PREP.md` Part 7 (§7.2 agent, §7.4 evals,
  §7.5 RAG, §7.6 tracer).
