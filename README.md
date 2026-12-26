# Did the same peptide reach the simulation?

[Interactive walkthrough](deck/index.html) · [Printable slides](deck/FK13.pdf) · [Speaker notes](deck/notes.md)

Open the downloaded HTML in a browser. Use the arrow keys or slide menu. The interactions work offline. Run `python deck/sync.py` after updating the result records to refresh the embedded data.

Six saved docking structures describe three versions of FK13, a 13-residue peptide. Both structures labelled M1 contain **only positions 3–12**. The other four contain all 13 positions. A comparison between these groups would change the represented length and termini as well as the intended substitution.

![Six poses on a common reference axis. The two M1 rows lack positions 1, 2 and 13.](results/coverage.svg)

The project examines how peptide length affects the interpretation of an FK13–DNA modelling exercise from SHRM computational biology training in 2020. Slide 6 plots the [100 wild-type HDOCK scores](examples/wt-scores.json) and highlights the two matching poses.

## Run the comparison

Use CPython 3.12 from this directory. The workflow uses only the standard library and runs offline.

```sh
python audit.py
python -m unittest discover -s tests -v
```

Open `build/coverage.svg` and `build/summary.json`. The tests compare both files byte for byte with [the saved results](results/summary.json). To try alternative inputs, copy the two example files and pass their paths with `--input` and `--segments`. Use `--out` to change the destination.

| Check | Expected observation | Evidence available here |
|---|---|---|
| Residue positions | Four full-length structures, two with ten positions | Recomputed from six derived position lists |
| Trajectory size | Two files of 20 complete frames each, a third of 184 plus 140,735 bytes | Recomputed from byte counts and record layout |
| Time labels | The two numerical filename labels differ from their paired restart clock readings | Recomputed from reported values |
| Export alignment | Frame one passes, frame two fails if box lengths are counted as coordinates | Synthetic two-frame example |

## How far can the evidence take us?

The private audit also traced the ten-residue structure into both simulation topologies and identified a consistent coordinate export error. The public records allow independent arithmetic and coverage checks. They do not establish raw structure identity or recreate the underlying simulation.

[Methods, attribution and data boundaries](docs/methods.md) · [Position records](examples/positions.json) · [Trajectory metadata](examples/segments.json) · [Tests](tests/test_audit.py)

## Rights

All rights reserved for original project material. Third-party material remains subject to its own terms. See [source notes](docs/methods.md#sources-and-reuse).
