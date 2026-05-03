#!/usr/bin/env python3
"""Export a verifiable proof bundle of the current pipeline state via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiProofBundleExport:
    @component.output_types(output=str)
    def run(self, output_path: str = "/tmp/aurekai-proof-bundle.tar.gz") -> dict:
        """Export a verifiable proof bundle of the current pipeline state"""
        out = subprocess.run(
            ["akai", "proof", "export", "--output", output_path],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiProofBundleExport()
    print(c.run(output_path="/tmp/aurekai-proof-bundle.tar.gz"))
