#!/usr/bin/env python3
"""Run the release gate check for the given version via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiReleaseGate:
    @component.output_types(output=str)
    def run(self, version: str = "0.8.0-alpha.4") -> dict:
        """Run the release gate check for the given version"""
        out = subprocess.run(
            ["akai", "release", "gate", "--version", version, "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiReleaseGate()
    print(c.run(version="0.8.0-alpha.4"))
