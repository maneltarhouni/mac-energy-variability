# Measurement protocol

## Fixed conditions

- Mac: MacBook Air (Mac16,13), Apple M4, 16 GB, macOS 15.5 (see data/machine_info_mac1.txt)
- Plugged into the mains
- Low Power Mode off
- Screen brightness at maximum
- All applications closed except the Terminal
- Sampling interval: 1 s (-i 1000)
- Samplers: cpu_power, gpu_power, ane_power
- Python 3.13.7 for the analysis script

## Step 1: idle measurement (10 minutes)

Do not touch the Mac while it runs.

    sudo powermetrics --samplers cpu_power,gpu_power,ane_power -i 1000 -n 600 -o idle_02.txt

Mean idle power P_idle = total energy / total duration.

## Step 2: task measurement (5 minutes each)

Each run lasts 300 samples (-n 300), so the measurement stops by itself.

### Low task: browsing and writing

    sudo powermetrics --samplers cpu_power,gpu_power,ane_power -i 1000 -n 300 -o task_low_01.txt

Start the task as soon as you press Enter:

| Time | Step |
|---|---|
| 0:00 to 1:30 | In Safari, search "Apple M4 chip specifications" and read the first result |
| 1:30 to 3:00 | Open a new tab, search "what is energy consumption of a laptop" and read one result |
| 3:00 to 4:00 | In TextEdit, copy two paragraphs from the page you just read and paste them into a new document |
| 4:00 to 5:00 | Save the document on the Desktop as test_low.txt and stop touching