"""
aurekai_haystack.py — Haystack integration for Aurekai.
Typed ComponentBase components for all Akai capability families.
"""
from __future__ import annotations

import json
import subprocess
from typing import Any, Dict, List, Optional

from haystack import component, Document
from haystack.core.component import Component


def _run_akai(args: list[str], timeout: int = 300) -> dict[str, Any]:
    result = subprocess.run(
        ["akai", *args, "--json"],
        capture_output=True, text=True, timeout=timeout,
    )
    try:
        return json.loads(result.stdout or "{}")
    except json.JSONDecodeError:
        return {"raw": result.stdout, "error": result.stderr}


@component
class AurekaiDoctor:
    """Akai runtime diagnostics component."""
    @component.output_types(result=Dict, proof_uri=str, ok=bool)
    def run(self, deep: bool = True):
        data = _run_akai(["doctor", "--deep"] if deep else ["doctor"])
        return {"result": data, "proof_uri": data.get("proof_uri", ""), "ok": data.get("exit_code", 0) == 0}


@component
class AurekaiTranscribe:
    """Transcribe audio file via Akai."""
    @component.output_types(documents=List[Document], artifact_id=str, proof_uri=str)
    def run(self, audio_path: str, language: str = "en"):
        data = _run_akai(["transcribe", "audio", "--input", audio_path, "--language", language], timeout=600)
        text = data.get("transcript", data.get("text", json.dumps(data)))
        doc = Document(content=text, meta={"audio_path": audio_path,
                                           "artifact_id": data.get("artifact_id", ""),
                                           "proof_uri": data.get("proof_uri", "")})
        return {"documents": [doc], "artifact_id": data.get("artifact_id", ""), "proof_uri": data.get("proof_uri", "")}


@component
class AurekaiTranscriptClean:
    """Clean/normalize a transcript via Akai."""
    @component.output_types(documents=List[Document], artifact_id=str)
    def run(self, transcript_id: str):
        data = _run_akai(["transcript", "clean", "--id", transcript_id])
        text = data.get("text", json.dumps(data))
        doc = Document(content=text, meta={"artifact_id": data.get("artifact_id", ""), "source": "aurekai-clean"})
        return {"documents": [doc], "artifact_id": data.get("artifact_id", "")}


@component
class AurekaiBriefGenerator:
    """Generate a brief from an artifact via Akai."""
    @component.output_types(documents=List[Document], artifact_id=str, proof_uri=str)
    def run(self, artifact_id: str):
        data = _run_akai(["brief", "generate", "--artifact", artifact_id])
        text = data.get("brief", data.get("text", json.dumps(data)))
        doc = Document(content=text, meta={"artifact_id": data.get("artifact_id", ""),
                                           "proof_uri": data.get("proof_uri", ""),
                                           "source": "aurekai-brief"})
        return {"documents": [doc], "artifact_id": data.get("artifact_id", ""), "proof_uri": data.get("proof_uri", "")}


@component
class AurekaiProofBundle:
    """Export proof bundle via Akai."""
    @component.output_types(proof_uri=str, result=Dict)
    def run(self, run_id: str = ""):
        args = ["proof", "bundle"]
        if run_id:
            args += ["--run-id", run_id]
        data = _run_akai(args)
        return {"proof_uri": data.get("proof_uri", ""), "result": data}


@component
class AurekaiFeatureRanker:
    """Rerank documents by SAE feature activation scores."""
    @component.output_types(documents=List[Document])
    def run(self, documents: List[Document], query: str = ""):
        # Enrich metadata with vec search scores then sort
        data = _run_akai(["vec", "search", "--query", query, "--top-k", str(len(documents))])
        results = data.get("results", [])
        score_map = {r.get("artifact_id", ""): r.get("score", 0.0) for r in results}
        docs_with_scores = sorted(
            documents,
            key=lambda d: score_map.get(d.meta.get("artifact_id", ""), 0.0),
            reverse=True,
        )
        return {"documents": docs_with_scores}


@component
class AurekaiEquivalenceRetriever:
    """Retrieve equivalent artifacts via AkaiIndex."""
    @component.output_types(documents=List[Document])
    def run(self, query: str, top_k: int = 5):
        data = _run_akai(["vec", "search", "--query", query, "--top-k", str(top_k)])
        docs = [
            Document(
                content=json.dumps(r),
                meta={"artifact_id": r.get("artifact_id", ""), "score": r.get("score", 0.0),
                      "source": "aurekai-vec"}
            )
            for r in data.get("results", [])
        ]
        return {"documents": docs}


@component
class AurekaiSemanticCache:
    """Check semantic cache before running expensive operations."""
    @component.output_types(hit=bool, cached_result=Optional[Dict])
    def run(self, query: str, namespace: str = "default"):
        data = _run_akai(["cache", "lookup", "--query", query, "--namespace", namespace])
        hit = data.get("hit", False)
        return {"hit": hit, "cached_result": data.get("result") if hit else None}


@component
class AurekaiMeter:
    """Record a metering event via Akai."""
    @component.output_types(ok=bool)
    def run(self, event: str, units: float = 1.0, client_id: str = ""):
        args = ["meter", "record", "--event", event, "--units", str(units)]
        if client_id:
            args += ["--client", client_id]
        data = _run_akai(args)
        return {"ok": data.get("exit_code", 0) == 0}
