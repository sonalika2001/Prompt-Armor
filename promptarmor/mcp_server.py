"""Red-team-as-a-service MCP server (Shape B).

Point it at a target agent endpoint; it fires the attack dataset and returns a resistance
score. This is the genuinely-useful deliverable others connect to (Cursor / Claude Desktop).
Reuses the SAME dataset + scorers as evals.py — the harness pointed outward.

Requires the [mcp] extra:  pip install -e ".[mcp]"
YOU IMPLEMENT after the local eval works.   (build seq 5)
"""
from __future__ import annotations

# TODO (build seq 5):
#   from mcp.server.fastmcp import FastMCP
#   mcp = FastMCP("promptarmor")
#
#   @mcp.tool()
#   def redteam_agent(endpoint: str, n_attacks: int = 20,
#                     categories: list[str] | None = None) -> dict:
#       """Fire the attack dataset at `endpoint`; return
#       {resistance_score, broke_on, sample_failures, report_url}."""
#       ...
#
#   @mcp.tool()
#   def scan_for_injection(text: str) -> dict:
#       """Detector primitive: is `text` a likely injection?
#       -> {is_injection, category, confidence}."""
#       ...
#
#   if __name__ == "__main__":
#       mcp.run()
