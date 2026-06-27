"""Model factory: hand Pydantic AI the right model object per provider.

Design note: Pydantic AI already normalizes tool-calling across OpenAI / Azure / Anthropic,
so we do NOT hand-roll the §7.3 adapter+decorator stack here (that lives in your LLD doc as
interview material). If eval re-runs across models get expensive, add a caching layer later
— see the TODO at the bottom.

YOU IMPLEMENT: get_model(). Config is read from environment (.env via python-dotenv).
"""
from __future__ import annotations
from dotenv import load_dotenv

load_dotenv()

# The four models the leaderboard compares. Use these names everywhere.
MODELS = ("gpt-4o-mini", "claude-haiku", "claude-sonnet")


def get_model(name: str):

    if name in MODELS:
        from pydantic_ai.models.openai import OpenAIModel
        from openai import AsyncOpenAI
        client = AsyncOpenAI(base_url=xyz,api_key=xyz)
        deployment = #azure deployment name
        return OpenAIModel(deployment,openai_client=client)
        
    
    raise NotImplementedError("TODO: build the Pydantic AI model factory — see docstring.")


# TODO (optional, later): a tiny response cache keyed on (model, messages) so re-running the
# same attack suite across models doesn't re-pay. This is the LLD §7.3 CachingProvider idea.
