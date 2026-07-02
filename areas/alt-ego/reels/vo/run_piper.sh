#!/usr/bin/env bash
# Alt. Ego keystone batch — local Piper TTS -> one .wav per card (FREE, CPU).
# Usage: put piper binary + voice model on PATH / in this folder, then: bash run_piper.sh
# Voice: en_US-ryan-high (controlled male). Swap MODEL to taste.
set -euo pipefail
MODEL="${PIPER_MODEL:-en_US-ryan-high.onnx}"
PIPER="${PIPER_BIN:-piper}"
OUT="wav"; mkdir -p "$OUT"

say () { echo "$2" | "$PIPER" --model "$MODEL" --output_file "$OUT/$1.wav"; echo "  -> $OUT/$1.wav"; }

# R1
say r1-c1 "I only opened it to prove it was another personality quiz."
say r1-c2 "Then it asked something no quiz had asked me."
say r1-c3 "Who are you when no one is keeping score."
say r1-c4 "Two seconds later it named the character I'd been performing, and the one underneath."
say r1-c5 "It wasn't flattering. It was accurate."
say r1-c6 "Then it started building my life around the real one."
say r1-c7 "Alt Ego. Know yourself, then become him."
# R2
say r2-c1 "You opened it expecting a vibe check."
say r2-c2 "It doesn't do vibes."
say r2-c3 "It names the character you run on autopilot, and the one you buried."
say r2-c4 "Every other app lets you escape into being anyone."
say r2-c5 "This one makes you become the one you already are."
say r2-c6 "Know yourself. Build yourself. Prove it."
say r2-c7 "Alt Ego. Beta, summer twenty twenty-six."
# R3
say r3-c1 "The aesthetic morning. Cold plunge, empty gym, the whole routine."
say r3-c2 "It looks disciplined."
say r3-c3 "So mid-routine I let it read the last thirty days."
say r3-c4 "Two seconds: disciplined on camera, avoidant off it. The gap I don't post."
say r3-c5 "The routine was a costume for a character I don't actually live as."
say r3-c6 "So it rebuilt the day around what I actually keep, not what I film."
say r3-c7 "Kept commitments. Not content."
say r3-c8 "Alt Ego. Summer twenty twenty-six."
# R4
say r4-c1 "Somewhere, someone your age already stopped guessing who they are."
say r4-c2 "You're still auditioning for a character you were handed."
say r4-c3 "One read of how you actually decide, and it separates the handed self from the true one."
say r4-c4 "That gap is the only thing between you and them."
say r4-c5 "Name it. Architect it. Prove it in a brotherhood that's watching."
say r4-c6 "Where rank is what you keep, not what you post."
say r4-c7 "Alt Ego. Beta, summer twenty twenty-six."
# R5
say r5-c1 "Picture the version of you twelve months out."
say r5-c2 "There are only two roads to him."
say r5-c3 "Road one is more quizzes, more streaks, more resets to zero."
say r5-c4 "Road two names your archetype, then counts what you actually kept, forty-seven and climbing."
say r5-c5 "Think identity test meets a brotherhood that actually checks."
say r5-c6 "The number can't be liked into existence. Only kept."
say r5-c7 "Which road, honestly."
say r5-c8 "Alt Ego. Summer twenty twenty-six."
echo "DONE -> $OUT/*.wav"
