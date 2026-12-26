# Evidence and methods

## Source and contribution

The historical materials come from a 2020 SHRM computational biology training project. They include a selection workbook, structure files, docking results and simulation records. Some records show a shared demonstration environment. Responsibility for individual historical runs remains unresolved. This project contributes a retrospective consistency analysis, tests and visualisation. It makes no claim of training a predictor, generating every historical run or experimentally validating a peptide.

The structural context is the human c-MYC promoter G-quadruplex [PDB 1XAV](https://www.rcsb.org/structure/1XAV), described by [Ambrus and colleagues](https://doi.org/10.1021/bi048242p). The archived parent sequence is labelled [PDB 5NMN](https://www.rcsb.org/structure/5NMN). Identifiers and the paper reference come from the archived records. External links provide context. The program makes no network requests.

## What is calculated here

**Residue coverage.** Each key in the position file identifies the archived label and selected pose number. WT denotes wild type. M1 and M2 are historical variant labels. Numbers are one-based positions in the corresponding full-length design. Convert each list to a presence mask over positions 1 through 13. Duplicate, missing-list or out-of-range inputs fail validation. Crosses mark positions absent from the coordinates. The two poses per label are selected examples, not independent replicates.

**Frame accounting.** Each segment record contains total bytes, header bytes, atom count, a restart reading in ps and an optional filename label in ns. Each coordinate occupies eight bytes. Ten fields fit on a line with a single LF byte. A separate line holds three box dimensions. For 20,136 atoms this gives 60,408 fields, 6,041 line endings and 25 box-record bytes, or 489,330 bytes per frame. Divide the post-header byte count by that size and report the remainder. This calculation assumes the archived layout. It cannot detect every malformed file of the correct size.

**Clock readings.** Convert the filename value to ps and compare the two numbers. The labels 10 and 20 ns are paired with clocks reading 250 and 450 ps. The other restart reads 1,050 ps. Restart history is incomplete. Elapsed durations and continuity remain unknown.

**Synthetic export example.** Two invented atoms give six coordinates per frame. Reading six numbers at a time without consuming the three box fields gives the correct first frame. The next frame starts with box dimensions in place of an atom. The test demonstrates this mechanism using invented numbers.

**Wild-type score plot.** The [score list](../examples/wt-scores.json) follows model numbers 1 through 100. Each value comes from the score remark of the corresponding wild-type HDOCK model. The two highlighted points identify coordinate matches within this collection. They provide no experimental affinity measurements or scores for the variants.

## What was checked privately

1. Map the peptide residues in each selected structure to the corresponding design by a unique contiguous match and check the original numbering. The archived WT and M2 structures span positions 1–13. Both M1 structures span 3–12. This does not reveal why the terminal residues are absent.
2. Match the receptor to model 1 of the archived 1XAV ensemble. Match selected WT coordinates and atom identities exactly to models 9 and 2 within the 100 surviving structures. The job identifiers differ, so shared geometry cannot establish unique job history.
3. Map all 562 atoms of selected M1 pose 1 to the prepared 924-atom system by ordered residue identity and atom name, allowing for terminal naming. Compare each coordinate within 0.00051 Å. The first 924 atoms remain in the solvated system after translation. Both topologies retain the ten represented peptide residues.
4. Check complete coordinate records against box boundaries. Compare the final coordinates of the two 20-frame segments with their respective restarts and the restarts with their named snapshots at rounding precision. Each corresponding export agrees only at frame one. Both exports match the flattened source numbers through the export length if box fields are included. This accounts for the observed shift without identifying the original software action.

The source structures, workbook, job bundles, screenshots and trajectories are excluded. The derived metadata is specific to this case. No new docking, simulation, affinity ranking or inference of biological efficacy forms part of the analysis.

## Sources and reuse

For the coordinate fields and optional three box lengths, see the [AMBER ASCII reader documentation](https://docs.rs/molframe-traj/latest/molframe_traj/format_amber/fn.parse_amber_ascii_trajectory.html). The specific line endings, header size and record lengths come from inspecting these files.

The project includes derived observations from SHRM training materials. The structural records, HDOCK results and software names belong to their respective sources. The rights notice covers original project material only.
