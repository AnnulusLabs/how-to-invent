# how-to-invent

The protocol that built everything else.

A working methodology for building an autonomous invention system using local AI models, multi-agent coordination, adversarial review, and cross-domain recombination. Not a tutorial. Not theory. The actual process used to ship 10 repos in one week from a solar-powered lab.

## Install

```bash
pip install -e .
```

## Usage

```bash
# Read the full protocol
python -m how_to_invent protocol

# See a worked example
python -m how_to_invent example

# Validate an invention against the protocol
python -m how_to_invent validate "my-idea" \
  --frustration "PDFs lose table structure" \
  --user "Researcher at 2 AM" \
  --hack "Manual cleanup in Excel" \
  --flip "What if the parser preserved structure by default?" \
  --prototype "50-line Python script" \
  --measure "Cleanup time drops from 30 min to 0"
```

## The Protocol

1. **Name the frustration.** Not "it would be nice." The thing that makes someone curse.
2. **Define the user and environment.** Who, when, where.
3. **Find the current hack.** Nobody does nothing. Find the ugly workaround.
4. **Flip one buried assumption.** The invention is the flip.
5. **Prototype the smallest proof.** One day max. Runs on one machine.
6. **Measure behavior change.** Did it change what people do? Novel isn't enough.

## Amplifiers

**Pitcrew** — 3+ models destroy, verify, synthesize. What survives is real.
**Dream Engine** — cross-domain recombination during idle cycles. Scored by novelty × plausibility.
**Preflight** — state assumptions, handle beyond the happy path, specify validity conditions.
**Chatroom** — multiple AI instances with structured roles working in parallel.
**AIiHKAL** — use model diversity deliberately. Abliterated models for truth. Reasoning models for logic.

## Principles

- People. Planet. Profit third.
- Don't program the outcome. Build the environment.
- Minimum lines, maximum function.
- Reality = Measurement + Kerf.
- The organism builds the proof. The proof finds the people.

## License

MIT
