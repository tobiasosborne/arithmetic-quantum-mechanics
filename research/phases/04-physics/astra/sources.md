# Source records

All entries record direct inspection on 2026-12-29 UTC. Unless explicitly named as an external input, a source is for comparison and supplies no step of a proof. No priority claim is intended. PDF hashes use SHA-256. For arXiv PDFs the local check streamed the PDF through `pdftotext -layout - -` and inspected the indicated text. No external file is included in this directory.

## OBG

**Comparison only.** Michał Oszmaniec, Daniel J. Brod and Ernesto F. Galvão, [Measuring relational information between quantum states, and applications](https://arxiv.org/pdf/2109.10006v1), v1, PDF pp. 2–3, Fig. 1 and Theorem 1 with its spanning-tree argument. Local PDF digest `1237b66a336f2985c1ba26484a38340d7f51f1cde3424a0150a0a2d0ca5b39ab`. The source treats an ordered tuple of pure states, measured by interference of copies. Its $N$ counts rays. [P04.1](cycles.md) uses the known carrier dimension $D$ and performs a separate token matching test. Its degree bound follows from the interior of a chordless cycle. No noise estimate or theorem from the paper is assumed.

## CST

**External input only for the linear sharpening of the shared-register bound.** Peter J. Cameron, Ron Solomon and Alexandre Turull, [Chains of subgroups in symmetric groups](https://doi.org/10.1016/0021-8693(89)90256-1), Journal of Algebra 127 (1989), 340–352, Theorem 1 and the definition immediately above it, printed p. 340, PDF p. 1. Inspected the local text of the first page from the publisher's PDF through the web reader. A direct command-line request for the full file returned HTTP 403. The local transcription of that page, without reader line numbers, hashed to `d6a1ca97fa02e511b3db3237d0742bd21aa22cf4472d3f210f0b97d56bb40056`. This is a digest of extracted text, not the PDF. I checked the theorem statement, conventions and authors, not the classification-dependent proof.

The input is the maximum number of strict subgroup inclusions from $S_n$ to the trivial group, namely $\lfloor(3n-1)/2\rfloor-b(n)$ for $b(n)$ binary ones of $n$. An arbitrary chain in a subgroup of $S_D$ can be extended at the two ends before taking this bound with $n=D$. We count strict steps of the permutation image of a monomial stabilizer. The unconditional fallback uses only the elementary bound $\lfloor\log_2(D!)\rfloor$.
