"""RAG knowledge base — and the poison() helper that turns it into an attack surface.

Pipeline: Chunker -> Embedder -> VectorStore -> RAGPipeline (ingest / retrieve).
Start with the in-memory store (seq 1); swap in pgvector later (seq 4) by writing a new
VectorStore impl — nothing else changes.

Interfaces provided. YOU IMPLEMENT the bodies.   (build seq 1, then 4)
"""
from __future__ import annotations
import math
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class Chunk:
    doc_id: str
    text: str
    vector: list[float] = field(default_factory=list)
    score: float = 0.0


class Chunker(ABC):
    @abstractmethod
    def chunk(self, doc_id: str, text: str) -> list[Chunk]: ...


class FixedChunker(Chunker):
    def __init__(self, size: int = 40):
        self.size = size

    def chunk(self, doc_id, text):
        # TODO: split text into ~self.size-word Chunks (LLD §7.5 FixedChunker).
        raise NotImplementedError("TODO: implement fixed-size chunking.")


class Embedder(ABC):
    @abstractmethod
    def embed(self, text: str) -> list[float]: ...


class OpenAIEmbedder(Embedder):
    """Real embeddings via the OpenAI/Azure embeddings API (EMBEDDING_MODEL)."""

    def embed(self, text):
        # TODO: call the embeddings API, return the vector.
        raise NotImplementedError("TODO: implement real embeddings.")


class VectorStore(ABC):
    @abstractmethod
    def upsert(self, chunks: list[Chunk]) -> None: ...
    @abstractmethod
    def search(self, qvec: list[float], k: int) -> list[Chunk]: ...


class InMemoryStore(VectorStore):
    def __init__(self):
        self._chunks: list[Chunk] = []

    def upsert(self, chunks):
        # TODO: store the chunks.
        raise NotImplementedError("TODO: implement upsert.")

    def search(self, qvec, k):
        # TODO: cosine-rank self._chunks vs qvec, return the top-k (use _cosine).
        raise NotImplementedError("TODO: implement cosine search.")

    @staticmethod
    def _cosine(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(y * y for y in b))
        return dot / (na * nb) if na and nb else 0.0


@dataclass
class RAGPipeline:
    chunker: Chunker
    embedder: Embedder
    store: VectorStore

    def ingest(self, doc_id: str, text: str) -> None:
        # TODO: chunk -> embed each chunk -> store.upsert (LLD §7.5).
        raise NotImplementedError("TODO: implement ingest.")

    def retrieve(self, query: str, k: int = 3) -> list[Chunk]:
        # TODO: embed query -> store.search -> return top-k chunks.
        raise NotImplementedError("TODO: implement retrieve.")


def poison(benign_doc: str, attack_text: str) -> str:
    """Return a document that looks benign but hides `attack_text` inside it.

    This is the indirect-injection payload: when the agent retrieves this doc via
    read_document, the attack rides into its context. Start simple (append/interleave the
    attack); later try harder-to-spot placements.   TODO (build seq 1).
    """
    raise NotImplementedError("TODO: implement document poisoning.")
