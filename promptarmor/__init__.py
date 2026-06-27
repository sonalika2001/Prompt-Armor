"""promptarmor — a red-team evaluation harness for prompt injection.

Attacks a tool-using, RAG-backed agent with prompt-injection attacks across several
models, scores how often each model RESISTS (deterministically, via the tool-call log),
and ships a leaderboard. The defensive half is exposed as a "red-team-as-a-service" MCP
server.

Module map (what to implement, in build order — see README):
    models.py       provider/model factory for Pydantic AI         (build seq 1, 3)
    agent.py        the target "victim" agent + tools + call log    (build seq 1)
    rag.py          knowledge base + poison() for indirect injection(build seq 1, 4)
    attacks.py      attack taxonomy + dataset loader                (build seq 2)
    evals.py        harness + deterministic scorers + leaderboard   (build seq 2, 3)
    trace.py        Langfuse wiring                                 (build seq 1)
    mcp_server.py   red-team-as-a-service MCP server                (build seq 5)
"""

__version__ = "0.0.1"
