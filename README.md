# Parallel Sorting & Amdahl's Law Analysis

A small Python project that demonstrates **Amdahl's Law** through a parallel
implementation of Selection Sort using the `multiprocessing` module.

The program sorts three datasets of different sizes (small / medium / large)
using a variable number of worker processes (`P`), measures execution time
for each configuration, and visualizes the resulting speedup compared to the
theoretical linear speedup.

## How it works

The task is split into three strict phases:

1. **Split (sequential)** — the input list is divided into `P` equal chunks.
2. **Sort (parallel)** — each chunk is sorted independently in its own
   process using Selection Sort (`O(n^2)`).
3. **Merge (sequential)** — the sorted chunks are merged back into a single
   sorted list (`O(n)`).

For each file and each `P` (from 1 up to 8 or to the number of available CPU cores if you want),
the program measures:

- `Tp` — total execution time (split + parallel sort + merge)
- `Sp = T1 / Tp` — speedup relative to the fully sequential baseline `T1`

## Project structure

```
generate_data.py   # generates small.txt / medium.txt / large.txt with random integers
sorter.py           # selection_sort() and read_numbers() helpers
main.py             # split / worker / merge / parallel_sort + measurement loop
report.py           # matplotlib plotting (speedup graph + execution time graph)
```

## Requirements

- Python 3.10+
- matplotlib

```
pip install matplotlib
```

## Running

```
py -m venv .venv (For Windows Powershell)
.venv\Scripts\activate (For Windows Powershell)
python -m generate_data   # creates small.txt, medium.txt, large.txt
python -m main             # runs the experiment and produces the graphs
```

## Output

- `speedup.png` — Acceleration `Sp = T1/Tp` vs. number of processes `P`,
  compared against the ideal linear speedup line.
- `time.png` — Execution time `Tp` vs. number of processes `P`.

## Expected results

- **Small files**: negative speedup — process creation overhead outweighs
  any benefit from parallel sorting.
- **Medium files**: speedup improves up to a point, then plateaus as
  synchronization overhead catches up with the gains from parallelism.
- **Large files**: speedup scales close to linear, since the `O(n^2)`
  sorting cost dominates over process/IPC overhead.