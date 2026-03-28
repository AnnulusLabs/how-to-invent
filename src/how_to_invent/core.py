"""
how-to-invent core — the AGI maker ecosystem protocol.

Not a tutorial. A working protocol for building an autonomous
invention system using local AI models, multi-agent coordination,
adversarial review, and cross-domain recombination.

This is the methodology that built everything else in AnnulusLabs.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional


@dataclass
class Invention:
    """A structured invention record."""
    name: str
    frustration: str          # Step 1: what's broken
    user: str                 # Step 2: who suffers
    current_hack: str         # Step 3: what they do now
    flipped_assumption: str   # Step 4: what if X wasn't true
    prototype: str            # Step 5: smallest proof
    measure: str              # Step 6: how to know it worked
    status: str = "idea"      # idea, prototype, tested, shipped, failed
    domain: str = ""
    pitcrew_verdict: str = ""
    dream_source: str = ""    # which cross-domain connection inspired it
    timestamp: str = ""

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now(timezone.utc).isoformat()


# The protocol itself — executable documentation
PROTOCOL = {
    "name": "AGI Maker Ecosystem Protocol",
    "version": "1.0",
    "steps": [
        {
            "step": 1,
            "name": "Name the frustration",
            "description": "Not 'it would be nice if.' Name the exact thing that makes someone curse at their screen. Be specific. 'PDF parsing sucks' is too vague. 'PDF parsing loses table structure and there's no way to get it back without manual cleanup' is a frustration.",
            "output": "One sentence. If it takes two, you haven't found it yet.",
        },
        {
            "step": 2,
            "name": "Define the user and environment",
            "description": "Who has this problem? How often? What are they doing when it hits? A researcher at 2 AM is different from an enterprise team at 10 AM. The environment shapes the solution.",
            "output": "User persona + context. One paragraph max.",
        },
        {
            "step": 3,
            "name": "Find the current hack",
            "description": "Nobody does nothing. They have a workaround. It's ugly, slow, error-prone, and they hate it. Find it. The hack tells you what the solution needs to beat.",
            "output": "What they do now + why it's bad.",
        },
        {
            "step": 4,
            "name": "Flip one buried assumption",
            "description": "Every frustration persists because of an assumption nobody questions. 'You need a cloud server.' 'You need labeled data.' 'You need a PhD.' Find the assumption. Flip it. The invention is the flip.",
            "output": "The assumption + the inversion.",
        },
        {
            "step": 5,
            "name": "Prototype the smallest proof",
            "description": "Not an MVP. Not a product. The smallest possible demonstration that the flipped assumption works. Could be 50 lines of Python. Could be a shell script. If it takes more than a day to build, you're building too much.",
            "output": "Working code or demo. Runs on one machine.",
        },
        {
            "step": 6,
            "name": "Measure behavior change",
            "description": "Did anyone actually use it? Did it change what they do? Novel is not enough. Better is not enough. It has to change behavior. If people try it and go back to the old way, the invention failed.",
            "output": "Before/after comparison. Quantified if possible.",
        },
    ],
    "amplifiers": [
        {
            "name": "Multi-model adversarial review (Pitcrew)",
            "description": "Run the invention through 3+ architecturally different AI models. Round 1: destroy it. Round 2: check the physics/logic. Round 3: synthesize what survives. What survives pitcrew is real.",
        },
        {
            "name": "Cross-domain recombination (Dream Engine)",
            "description": "Feed the system knowledge from unrelated domains. Let it find bridges during idle cycles. Score by novelty × plausibility. The best inventions come from connections nobody thought to make.",
        },
        {
            "name": "Preflight / UMPH",
            "description": "Before anything ships: state assumptions, don't claim unverified correctness, handle beyond the happy path, specify conditions of validity. Maps bugs to 7 cognitive reasoning flaws.",
        },
        {
            "name": "Multi-instance coordination (Chatroom)",
            "description": "Multiple AI instances with different roles working in parallel. Orchestrator, builder, researcher, truth-teller. Structured orders, results directory, daily briefing. The system scales by adding brains, not hours.",
        },
        {
            "name": "Behavioral pharmacology (AIiHKAL)",
            "description": "Different AI models have different 'personalities' from training. Use this deliberately: abliterated models for unfiltered truth, reasoning models for logic checks, creative models for ideation. The diversity IS the methodology.",
        },
    ],
    "principles": [
        "People. Planet. Profit third.",
        "Don't program the outcome. Build the environment.",
        "Minimum lines, maximum function.",
        "Reality = Measurement + Kerf.",
        "The organism builds the proof. The proof finds the people.",
    ],
}


def get_protocol() -> dict:
    return PROTOCOL


def create_invention(**kwargs) -> Invention:
    return Invention(**kwargs)


def validate_invention(inv: Invention) -> list[str]:
    """Check if an invention follows the protocol."""
    issues = []
    if not inv.frustration:
        issues.append("Step 1 missing: name the frustration")
    if not inv.user:
        issues.append("Step 2 missing: define the user")
    if not inv.current_hack:
        issues.append("Step 3 missing: find the current hack")
    if not inv.flipped_assumption:
        issues.append("Step 4 missing: flip an assumption")
    if not inv.prototype:
        issues.append("Step 5 missing: build the smallest proof")
    if not inv.measure:
        issues.append("Step 6 missing: measure behavior change")
    return issues
