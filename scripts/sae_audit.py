#!/usr/bin/env python3
"""Run a Sparse Autoencoder (SAE) audit on the given model via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiSaeAudit:
    @component.output_types(output=str)
    def run(self, model_id: str = "default") -> dict:
        """Run a Sparse Autoencoder (SAE) audit on the given model"""
        out = subprocess.run(
            ["akai", "sae", "audit", "--model", model_id, "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiSaeAudit()
    print(c.run(model_id="default"))
