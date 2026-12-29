# Source records

All entries record direct inspection on 2026-12-29 UTC. Unless explicitly named as an external input, a source is for comparison and supplies no step of a proof. No priority claim is intended. PDF hashes use SHA-256. For arXiv PDFs the local check streamed the PDF through `pdftotext -layout - -` and inspected the indicated text. No external file is included in this directory.

## OBG

**Comparison only.** Michał Oszmaniec, Daniel J. Brod and Ernesto F. Galvão, [Measuring relational information between quantum states, and applications](https://arxiv.org/pdf/2109.10006v1), v1, PDF pp. 2–3, Fig. 1 and Theorem 1 with its spanning-tree argument. Local PDF digest `1237b66a336f2985c1ba26484a38340d7f51f1cde3424a0150a0a2d0ca5b39ab`. The source treats an ordered tuple of pure states, measured by interference of copies. Its $N$ counts rays. [P04.1](cycles.md) uses the known carrier dimension $D$ and performs a separate token matching test. Its degree bound follows from the interior of a chordless cycle. No noise estimate or theorem from the paper is assumed.

## CST

**External input only for the linear sharpening of the shared-register bound.** Peter J. Cameron, Ron Solomon and Alexandre Turull, [Chains of subgroups in symmetric groups](https://doi.org/10.1016/0021-8693(89)90256-1), Journal of Algebra 127 (1989), 340–352, Theorem 1 and the definition immediately above it, printed p. 340, PDF p. 1. Inspected the local text of the first page from the publisher's PDF through the web reader. A direct command-line request for the full file returned HTTP 403. The local transcription of that page, without reader line numbers, hashed to `d6a1ca97fa02e511b3db3237d0742bd21aa22cf4472d3f210f0b97d56bb40056`. This is a digest of extracted text, not the PDF. I checked the theorem statement, conventions and authors, not the classification-dependent proof.

The input is the maximum number of strict subgroup inclusions from $S_n$ to the trivial group, namely $\lfloor(3n-1)/2\rfloor-b(n)$ for $b(n)$ binary ones of $n$. An arbitrary chain in a subgroup of $S_D$ can be extended at the two ends before taking this bound with $n=D$. We count strict steps of the permutation image of a monomial stabilizer. The unconditional fallback uses only the elementary bound $\lfloor\log_2(D!)\rfloor$.

## KL

**Comparison only.** Emanuel Knill and Raymond Laflamme, [A Theory of Quantum Error-Correcting Codes](https://arxiv.org/pdf/quant-ph/9604034v1), v1, Theorem 3.2 and equations (19)–(20), PDF pp. 13–14. Local digest `756239de9df3e2b29024248fe2681ecd9dd658f28f673a209a1ebd701b8c1950`. The source distinguishes equality of the diagonal error products and vanishing of the cross terms for a subspace code. For a known erasure, products of its partial matrix elements are the whole erased observable algebra. Both directions and the decoder are derived in the local recovery argument.

## BO

**Comparison only.** Cédric Bény and Ognyan Oreshkov, [General conditions for approximate quantum error correction and near-optimal recovery channels](https://arxiv.org/pdf/0907.5391v4), v4, PDF pp. 2–3, Theorem 1 equation (3) and the identity-channel specialization. Local digest `8a9f90c65e5052a4c9243bd0e4d568c9484773c5c1b9cd6fa037a9bca2d784a7`. Their two-channel complement optimisation specializes to the identity target for the recovery problem here. I inspected the stated optimization and specialization. The local proof uses finite-dimensional contractions and explicitly specifies root fidelity.

## K

**Comparison only.** A. Yu. Kitaev, [Fault-tolerant quantum computation by anyons](https://arxiv.org/pdf/quant-ph/9707021v1), v1, PDF pp. 3–4 equations (2)–(3) with the loop and cut test, pp. 11–12 equations (11)–(14) on vertex averages, plaquette flatness and ground sectors. Local digest `095171071c8735471da47b929da4d2623d847dff9873d40930cdc169b96cb514`. These are the pertinent precedents for the vertex/face Hamiltonian. No stability assertion is taken from the heuristic perturbation discussion.

## DKLP

**Comparison only.** Eric Dennis, Alexei Kitaev, Andrew Landahl and John Preskill, [Topological quantum memory](https://arxiv.org/pdf/quant-ph/0110143v1), v1, PDF pp. 19–20, equations (47)–(49) and (55). Local digest `1be59bbc46ec6abd33b1e9bf0ad2e2a5ed905e03337a3f46d89ceaa4e984db59`. The paper compares actual error chains and minimum-weight recovery chains, counting nontrivial self-avoiding paths with measurement noise. The single-round argument below uses its own graph count, assumes a perfect syndrome, and does not import their numerical threshold.

## FDY

**Comparison only.** Yuan Feng, Runyao Duan and Mingsheng Ying, [Locally undetermined states, generalized Schmidt decomposition, and an application in distributed computing](https://arxiv.org/pdf/0808.2938v2), v2, PDF p. 5 Theorem 1 equation (4), p. 10 Theorem 3 equations (24)–(25). Local digest `3acdf2cced64561258939df110dbced3cd2652f9a9fdedc832c88ce29ac19578`. Inspected the phase-block characterization and the fully decomposed case for at least three sites. [P04.13](privacy.md#proof) derives simultaneous blocks by commuting local actions on one fixed family, then computes optimal reference recovery on its entire coherent span.
