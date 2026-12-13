# PC-000795 · Strongly hooked passages at grid number eight

The two directed counts are **5,290,652** trefoil-to-unknot and **876,448**
unknot-to-trefoil. The excess is **4,414,204**. Eight is the largest grid
number in the benchmark. The certificate resolves all 3,704 ambiguous
canonical words, including those unnecessary for these two counts.

## Reproduce

Run here with Python 3.10+ and NumPy. Set `VERIFIER` to the official
PC-000795 `tests/verifier` directory containing `check.py` and `records.json`.
The default below assumes the campaign layout. Do not use `-O` or `-OO`.

```sh
VERIFIER=../../hf_pc_tasks/tasks/PC-000795/tests/verifier
python3 -B generate_certificate.py "$VERIFIER/check.py"
python3 -B "$VERIFIER/check.py" submission | diff -u check_output.txt -
```

The first command after assignment is optional for checking the shipped
`submission/certificate.json`. Allow several minutes for the two full
enumerations. The generator constructs single cycles and traces crossings
itself; it loads the official diagram rules from the supplied trusted script.
The checker starts a separate enumeration from partial mark permutations.

`Proof.md` gives the normalization, a combinatorial census check, and the
full three-class table. `log.md` records the search and file digests.
`check_output.txt` contains only the original JSON verdict. This is a
one-step count in a finite diagram model, not a steady-state calculation.
