# A proof of the Bengtsson–Grassl conjecture on almost-flat SIC fiducials

Build `note.pdf` from `note.tex` with Tectonic 0.17.0: `tectonic note.tex`.
Set `SOURCE_DATE_EPOCH=1795824000` to reproduce the PDF timestamp.
With a standard TeX Live installation, run `pdflatex note.tex` twice to
resolve cross-references. The bibliography is included in `note.tex`.

Theorem 1 gives the odd-dimensional X-overlap identity. The Lean
declaration [`BengtssonGrasslAlmostFlatSIC.result`](https://github.com/the-omega-institute/trureturing/blob/d4a6bd75fd78850fed8cf60aebb6ce7fceffa2e1/D5/S3/Quantum/Magic/BengtssonGrasslAlmostFlatSIC.lean#L310)
proves its unnormalized form. The note gives written proofs of the normalized
displacement sum, the cyclic even-dimensional obstruction and the exact
squared-error identity and stability bound for odd-dimensional almost-flat
vectors without a SIC assumption.

`python3 verify_qutrit.py` checks the nine squared Weyl overlaps and two
X-overlap identities exactly for the vector `i(2,-1,-1)` in dimension 3,
and the squared-error identity for that vector and the non-SIC vector
`(2i,1,-1)`.

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
