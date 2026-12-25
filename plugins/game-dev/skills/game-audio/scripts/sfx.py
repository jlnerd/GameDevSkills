#!/usr/bin/env python3
"""Synthesize simple game sound effects as 16-bit mono WAV, standard library only."""
import argparse
import math
import random
import struct
import sys
import wave

RATE = 44100
PEAK = 0.8

# name: (seconds, start Hz, end Hz, waveform, noise mix 0..1)
PRESETS = {
    "jump": (0.18, 260, 620, "square", 0.0),
    "pickup": (0.22, 880, 1320, "sine", 0.0),
    "hit": (0.16, 220, 70, "square", 0.55),
    "laser": (0.25, 1400, 220, "saw", 0.05),
    "explosion": (0.7, 120, 30, "saw", 0.85),
    "blip": (0.07, 660, 660, "square", 0.0),
}


def oscillator(kind, phase):
    if kind == "sine":
        return math.sin(2 * math.pi * phase)
    if kind == "square":
        return 1.0 if phase % 1 < 0.5 else -1.0
    return 2 * (phase % 1) - 1


def synthesize(preset, seed=0):
    seconds, start, end, kind, noise = PRESETS[preset]
    rng = random.Random(seed)
    # Seed 0 is the preset itself; other seeds give nearby variants.
    shift = 1.0 if seed == 0 else rng.uniform(0.85, 1.15)
    total = int(RATE * seconds)
    phase, held, samples = 0.0, 0.0, []
    for i in range(total):
        t = i / total
        phase += (start + (end - start) * t) * shift / RATE
        if i % 4 == 0:
            held = rng.uniform(-1, 1)
        value = (1 - noise) * oscillator(kind, phase) + noise * held
        attack = min(1.0, i / (RATE * 0.005))
        samples.append(value * attack * (1 - t) ** 2)
    loudest = max(abs(s) for s in samples) or 1.0
    return [s * PEAK / loudest for s in samples]


def write_wav(path, samples):
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(struct.pack(f"<{len(samples)}h", *(int(s * 32767) for s in samples)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preset", choices=sorted(PRESETS))
    parser.add_argument("output")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    samples = synthesize(args.preset, args.seed)
    write_wav(args.output, samples)
    print(f"{args.output}: {len(samples) / RATE:.2f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
