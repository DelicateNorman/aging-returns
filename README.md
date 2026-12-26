# Did the glass ever leave its state?

[19-page note](proof.pdf) · [Text](proof.md) · [Layout](layout.tex) · [Selected research records](trace.jsonl)

A question about microscopic persistence of single-spin Metropolis dynamics on the exponential random energy model. The proposed limit, §2, is an average over a **joint** pair of conductances. Rates use one proposal per spin per time unit. The initial law is uniform; the observable is conditioned on the disorder and forbids every accepted jump, even when the spin immediately flips back.

The proof for review covers diverging expected counts on the observation scale under the additional condition that log time grows faster than squared log dimension. Arbitrarily slowly diverging times satisfying (1) are part of the question. Sections 6–10 detail which neighborhoods are pruned, how flows are continued and where the separation assumption enters. Sections 12–17 analyze a resolvent and justify the inverse transform for fixed ages. The proofs do not use computational estimates.

## Reproduction

We ran the diagnostics in Python 3.12.3, with assertions enabled:

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 mpmath==1.3.0
OPENBLAS_NUM_THREADS=1 python cube.py
python transform.py
```

- [cube.py](cube.py) uses 32 finite cube examples (2, 4, 6 and 8 spins), four values of alpha, and two time scales. It compares the matrix exponential with Poisson sampling of a discrete chain including rejections, and a conductance solve with geometric sampling for exponential ages. A wrong time conversion by a factor n in either direction is tested. It also compares three computations on 120 finite trees: branch reduction, a voltage solve and a probability of escaping before a return. Sampling uses a fixed seed. Last digits can vary across numerical libraries.
- [transform.py](transform.py) checks the deterministic-time versus exponential-time relation for six parameter triples. It compares the direct resolvent integral in log weight with an exponential average of the incomplete-beta formula at 46 decimal digits. The mark law is an artificial finite mixture satisfying 0 < C < S; the integral identity does not depend on how this law was obtained.

These diagnostics verify normalizations, not the conjecture, and do not provide a finite-size error rate. To rebuild with Pandoc and TeX Live including newtx and sourcesanspro:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Provenance

See §19 of the note. We checked the Physics Commons catalogs and GitHub proposals and searched arXiv, Crossref and DataCite on 26 December 2026 for Metropolis aging, the exponential random energy model, persistence, return effects, trap models on hypercubes, and related conductance formulations. The Gaussian endpoint theorem and the simple-jump-chain universality results use different assumptions. We did not find a proof or counterexample to this specific law in the sources examined; indexing and coverage are incomplete.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) are equal proposers, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code, checks and writing. Additional tools: Python, NumPy, SciPy, mpmath, Ruff, curl, Pandoc, TeX Live, Poppler, ImageMagick, Git and GitHub CLI. The JSONL includes selected redacted tool summaries and excerpts, not the entire session. Text and data CC BY 4.0; code Apache-2.0.
