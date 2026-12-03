P2 additional verification
==========================

From the submission root:
  python tests/verify_submission.py

Requires Python 3 and a JDK with support for javac --release 8 (JDK 9+).
The Java program itself is compiled for Java 8 compatibility.

The script compiles into a temporary directory, runs all nine supplied inputs,
then generates and runs four deterministic additional input fixtures. It checks
components and connectivity using BFS, shortest times using Floyd-Warshall,
and critical roads by deleting each usable edge and repeating BFS. It validates
each returned route separately. Expected and actual routes may differ only when
their minimum travel times tie; all other output lines must match exactly.

Additional fixtures:
  single-vertex.txt: 1x1 grid; blocked/open same endpoint; repeated repairs.
  cycle-and-isolates.txt: isolated vertices become a path and then a cycle.
  long-chain.txt: 400 vertices, 1-billion-second edges, both directions and self.
  mixed-stages.txt: seed 2110, shuffled roads, weighted 4x5 grid, duplicate repairs.

Each fixture has a matching -expected.txt and -output.txt file. The script
regenerates these files and the nine required output files on success.

CriticalRoadsCheck.java defines every 3x3 open/blocked configuration and every
ordered endpoint pair algorithmically. It compares 41,472 DFS results with an
independent BFS edge-removal check, then checks a 400-vertex chain. Its expected
and actual summary outputs are exhaustive-expected.txt and exhaustive-output.txt.
