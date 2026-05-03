<p align="center">
  <img src="https://raw.githubusercontent.com/aurekai/aurekai/main/assets/aurekai-logo.svg" alt="Aurekai" width="520" />
</p>

# `aurekai-haystack` · v0.8.0-alpha.5

Official Haystack integration for Aurekai — 8 typed `@component` classes covering intake, proof, memory, commerce, and routing.

## Components

| Component | Family | Description |
|---|---|---|
| `AurekaiDoctor` | runtime | Deep diagnostics → `result`, `proof_uri`, `ok` |
| `AurekaiTranscribe` | intake | Audio → Documents with proof_uri metadata |
| `AurekaiTranscriptClean` | intake | Transcript normalization → Documents |
| `AurekaiBriefGenerator` | publish | Artifact → Brief documents |
| `AurekaiProofBundle` | proof | Export proof bundle → `proof_uri` |
| `AurekaiFeatureRanker` | memory | Rerank documents by SAE/vec scores |
| `AurekaiEquivalenceRetriever` | memory | Vec search retriever → Documents |
| `AurekaiSemanticCache` | memory | Cache lookup → `hit`, `cached_result` |
| `AurekaiMeter` | commerce | Record metering event |

## Pipeline Example

```python
from haystack import Pipeline
from aurekai_haystack import AurekaiTranscribe, AurekaiTranscriptClean, AurekaiBriefGenerator, AurekaiProofBundle

pipe = Pipeline()
pipe.add_component("transcribe", AurekaiTranscribe())
pipe.add_component("clean", AurekaiTranscriptClean())
pipe.add_component("brief", AurekaiBriefGenerator())
pipe.add_component("proof", AurekaiProofBundle())

pipe.connect("transcribe.artifact_id", "clean.transcript_id")
pipe.connect("clean.artifact_id", "brief.artifact_id")

result = pipe.run({"transcribe": {"audio_path": "audio.wav", "language": "en"}})
```


Aurekai integration surface for Haystack.

Status: active
Type: agent

## Core Template Set

- doctor-deep
- manifest-verify
- model-memory-pack
- sae-audit
- semantic-cache-bench
- proof-bundle-export
- release-gate

## Canonical References

- Platform: https://github.com/aurekai/aurekai
- Native runtime: https://github.com/aurekai/native-runtime
- Integration registry: https://github.com/aurekai/aurekai/blob/main/registry/integrations.json
- Ecosystem map: https://github.com/aurekai/aurekai/blob/main/ECOSYSTEM_NAMES.md
