# mac-energy-variability

Research Initiation 2026-2027 (Green Computing), M2 SIGLIS / Industry 4.0,
Université de Pau et des Pays de l'Adour.

## Question

How much does the energy consumption of a task vary when different people
perform it on a Mac, and is the variation due to the user's behaviour, the
hardware, or the software?

## Method (work in progress)

- Power is read with `powermetrics`, the utility shipped with macOS, at a 1 s
  interval, using the `cpu_power`, `gpu_power` and `ane_power` samplers.
- Each Mac is first measured at rest (idle) to get its mean idle power `P_idle`.
- For a task of duration `T`, the energy attributed to the task is
  `E_task = E_total - P_idle * T`.
- `powermetrics` covers the processor, graphics and Neural Engine, not the
  display or the rest of the machine, so results describe chip energy.

## Content

| Path | What it is |
|---|---|
| `protocol.md` | The measurement protocol and fixed conditions |
| `scripts/analyze.py` | Computes `P_idle`, the duration and `E_task` from two `powermetrics` files |
| `data/idle_02.txt` | Idle measurement of Mac 1 (600 samples, about 10 minutes) |
| `data/machine_info_mac1.txt` | Hardware and software of Mac 1 |

## Reproduce

    sudo powermetrics --samplers cpu_power,gpu_power,ane_power -i 1000 -n 600 -o idle_02.txt
    sudo powermetrics --samplers cpu_power,gpu_power,ane_power -i 1000 -o task_01.txt
    python3 scripts/analyze.py idle_02.txt task_01.txt

For the task measurement, stop `powermetrics` with Control + C.

## Status

First idle measurement on Mac 1 (MacBook Air, Apple M4, macOS 15.5).
No task or participant data yet. Participant data will be added only in
anonymised form.