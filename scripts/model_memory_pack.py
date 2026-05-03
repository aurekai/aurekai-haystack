#!/usr/bin/env python3
"""Pack model memory artifacts for the given tag via Haystack component."""
import subprocess
from haystack import component


@component
class AurekaiModelMemoryPack:
    @component.output_types(output=str)
    def run(self, tag: str = "latest") -> dict:
        """Pack model memory artifacts for the given tag"""
        out = subprocess.run(
            ["akai", "pack", "--tag", tag, "--json"],
            capture_output=True, text=True
        )
        return {"output": out.stdout + out.stderr}


if __name__ == "__main__":
    c = AurekaiModelMemoryPack()
    print(c.run(tag="latest"))
