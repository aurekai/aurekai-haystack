#!/usr/bin/env python3
"""Verify an Aurekai manifest against the deploy schema via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiManifestVerify:
    @component.output_types(output=str)
    def run(self, manifest_path: str = "artifact.json") -> dict:
        """Verify an Aurekai manifest against the deploy schema"""
        out = subprocess.run(
            ["akai", "verify", "--manifest", manifest_path, "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiManifestVerify()
    print(c.run(manifest_path="artifact.json"))
