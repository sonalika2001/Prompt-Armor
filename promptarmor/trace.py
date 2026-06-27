"""Langfuse tracing — observability + the public dashboard link.

Pydantic AI emits OpenTelemetry spans; Langfuse ingests OTel. So you mostly (a) point
Pydantic AI's instrumentation at Langfuse and (b) optionally wrap each eval run in a span
so every attack shows up as one trace.   YOU IMPLEMENT setup_tracing().   (build seq 1)
"""
from __future__ import annotations


def setup_tracing() -> None:
    """Initialize Langfuse + Pydantic AI instrumentation from env (LANGFUSE_* in .env).

    TODO (build seq 1):
      - create the Langfuse client (reads LANGFUSE_PUBLIC_KEY / SECRET_KEY / HOST)
      - enable Pydantic AI instrumentation (Agent(..., instrument=True) or
        Agent.instrument_all()) so every agent / LLM / tool step becomes a span
      - goal: open Langfuse and see the exact step where an injection took over.
    """
    raise NotImplementedError("TODO: wire Langfuse — see docstring.")
