#!/usr/bin/env python3
"""Benchmark the Aurekai semantic cache via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiSemanticCacheBench:
    @component.output_types(output=str)
    def run(self, queries: int = 100) -> dict:
        """Benchmark the Aurekai semantic cache"""
        out = subprocess.run(
            ["akai", "cache", "bench", "--queries", str(queries), "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiSemanticCacheBench()
    print(c.run(queries=100))
