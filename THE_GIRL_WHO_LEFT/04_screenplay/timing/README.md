# Runtime calculation

`timing_read.py` reads the Fountain screenplay and writes one row per scene with the components of its duration and the total. Every rate lives in `timing_rates.json`, so the calculation is data rather than code.

## Rerun it

From this folder, with the screenplay two levels up:

    python3 timing_read.py \
      --fountain ../THE_GIRL_WHO_LEFT_feature.fountain \
      --rates timing_rates.json \
      --acts ../scene_acts.csv \
      --out timing_output.csv

The run prints the picture total, the act totals and the longest scenes. The same source and the same rates always give the same numbers.

## What it does not do

It does not read the script aloud and it does not model a performance. It derives a duration from words on the page by the rules in `THE_GIRL_WHO_LEFT_timing_method.pdf`. A table read or a cut replaces the figure rather than being averaged with it.

## Files

- `THE_GIRL_WHO_LEFT_timing_method.pdf`: the rules, the rates and their sources, the results, the sensitivity range, and every scene's figure.
- `timing_output.csv`: per scene, the dialogue and action word counts, the component seconds and the total.
- `timing_read.py`: the tool.
- `timing_rates.json`: the rates, including each character's words per minute.
