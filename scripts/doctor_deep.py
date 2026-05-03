#!/usr/bin/env python3
"""Run Aurekai doctor --deep and return structured diagnostics via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiDoctorDeep:
    @component.output_types(output=str)
    def run(self, ) -> dict:
        """Run Aurekai doctor --deep and return structured diagnostics"""
        out = subprocess.run(
            ["akai", "doctor", "--deep", "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiDoctorDeep()
    print(c.run())
