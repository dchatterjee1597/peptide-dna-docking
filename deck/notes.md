# From sequence to simulation

Allow about six minutes including the interactions. Use the slide menu for questions. Left and right arrows step through the talk. Home and End jump to the first and last slides.

| Slide | Speaking cue | Evidence |
|---|---|---|
| 1 · 20 s | Ask what a missing end would do to a comparison intended to change just one amino acid. Point to the gaps at both ends. | [Coverage results](../results/summary.json) |
| 2 · 30 s | A residue is one amino acid in the chain. Positions 17–29 in the parent become 1–13 in the fragment. The DNA provides a common reference for the poses. | [5NMN](https://www.rcsb.org/structure/5NMN), [1XAV](https://www.rcsb.org/structure/1XAV) |
| 3 · 30 s | Compare the lengths first. Both poses for each variant agree. Each bar shows one common count, not a sum. | [Position records](../examples/positions.json) |
| 4 · 30 s | Each variant changes one position relative to wild type. Both positions lie inside the M1 fragment. | Selection workbook, first sheet, rows 2–4 |
| 5 · 45 s | Select WT-1, M1-1, M1-2 and M2-1. Position 10 is still there in M1. That fact alone would miss the change at both ends. | [Position lists](../examples/positions.json) |
| 6 · 30 s | Switch between the selected poses. The highlighted scores belong to the matching wild-type models. Job identifiers differ, so geometry alone cannot establish a common run. | [Scores in model order](../examples/wt-scores.json) and [methods](../docs/methods.md) |
| 7 · 40 s | Step through all three systems. The total number of atoms grows during preparation. Count the peptide residues separately to see what remains unchanged. | Methods, item 3 |
| 8 · 50 s | Start at frame 1. Ask where 21, 22 and 23 belong. Switch to frame 2. A single misplaced triple shifts the interpretation of every following atom. The values here are invented. | [Synthetic example](../audit.py), frame_demo, and methods, item 4 |
| 9 · 35 s | Read 250 picoseconds as 0.25 nanoseconds. An incomplete restart history leaves the origin of that clock uncertain. Avoid summing the readings. | [Segment records](../examples/segments.json) |
| 10 · 30 s | Ask whether the substitution alone could explain a change in the pose. The missing ends provide another explanation. | [Interpretation](../docs/methods.md) |
| 11 · 30 s | Close on the fragment. A question about the full peptide remains open. For technical questions, distinguish the original SHRM training exercise from the subsequent analysis. | [Methods and run instructions](../README.md) |
