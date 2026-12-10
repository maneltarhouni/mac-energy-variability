"""Compute the task energy from two powermetrics text files.

Usage:
    python3 analyze.py idle_02.txt task_01.txt

The first file is the idle measurement, the second one the task measurement.
Both must have been recorded with:
    sudo powermetrics --samplers cpu_power,gpu_power,ane_power -i 1000 -o <file>
"""
import re
import sys


def load(path):
    """Return (number of samples, duration in s, energy in J) of one file."""
    elapsed, power = [], []
    for line in open(path, errors="ignore"):
        m = re.search(r"\(([\d.]+)ms elapsed\)", line)
        if m:
            elapsed.append(float(m.group(1)) / 1000)
        m = re.search(r"Combined Power \(CPU \+ GPU \+ ANE\):\s*([\d.]+)\s*mW", line)
        if m:
            power.append(float(m.group(1)) / 1000)
    n = min(len(elapsed), len(power))
    if n == 0:
        sys.exit("No samples found in " + path)
    elapsed, power = elapsed[:n], power[:n]
    duration = sum(elapsed)
    energy = sum(p * t for p, t in zip(power, elapsed))
    return n, duration, energy


n0, T0, E0 = load(sys.argv[1])
p_idle = E0 / T0
n1, T1, E1 = load(sys.argv[2])
e_task = E1 - p_idle * T1

print(f"idle: {p_idle:.3f} W over {T0:.0f} s")
print(f"task: {T1:.0f} s, mean {E1 / T1:.3f} W, E_total {E1:.1f} J")
print(f"E_task = {e_task:.1f} J ({e_task / 3600:.4f} Wh)")