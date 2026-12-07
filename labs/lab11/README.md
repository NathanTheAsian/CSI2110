# CSI2110 Lab 11: Hash Tables

Name: Nathan Ng
Student number: 300494064

## Compile and run

From the extracted lab11 directory, using Java 8 or later:

```text
javac *.java
java ToyTest
java HashingTest
java HashTableVerification
```

Keep both supplied text files in the working directory.

## Implementation

Completed get and put in ArrayHashTable and ChainedHashTable, and the three
unfinished stepping functions. Insertion returns true for both a new mapping
and an update. Array insertion returns false if its probe sequence has no free
slot. Updating a mapping does not increase the element count. Deleted array
entries are tombstones: lookup skips them, and insertion searches beyond them
for an existing key before reusing their slot. Chained removal also updates
the element count. Null values are supported; null keys are not supported.

The array index is (h1(key) + step(i)) modulo the table size m, for
i = 0, ..., m - 1. The stepping functions are:

- Linear probing: i.
- Quadratic probing: i squared.
- Double hashing: i times d, where d = 1 + floorMod(h2(key), m - 1).
- Quadratic double hashing: i squared times d, reduced modulo m.

For m = 1, d is 1. Modular arithmetic handles negative hash values and avoids
overflow when combining the primary hash and probe offset. Prime table sizes
give double hashing a full-table probe sequence. Quadratic sequences may
visit only some slots and can fail to insert even if other slots are empty.
The supplied hash functions and text tokenization are preserved; tokenization
includes the empty string produced by blank or punctuation-only tokens.

## Statistics and observations

Total number of Probes counts slots examined by put, including updates and
unsuccessful attempts. The starter's Average Probe Depth divides this total
by the current number of distinct entries, not the number of put calls.
Chaining counts a collision when a new key is added to a nonempty bucket;
updates do not count as collisions. Both counters are cumulative.

| Input | Tokens | Distinct keys | Table size | Count of "the" |
| --- | ---: | ---: | ---: | ---: |
| TheOdysseyBook1.txt | 4113 | 993 | 1009 | 151 |
| TheAeneidBook1-3.txt | 23998 | 4255 | 4283 | 1614 |

All five variants store all distinct keys and reproduce every frequency on
these inputs. The arrays are almost full (load factors about 0.984 and 0.993).
Linear probing uses the most probes on both inputs, consistent with primary
clustering. The other probing strategies reduce the total probe count here.
Chaining can exceed a load factor of one, whereas these fixed-size arrays
cannot. Expected lookup/insertion time is O(1) under suitable hashing and
controlled load; worst-case time is O(m) for these array tables and O(n) for
a chained table with all n entries in one bucket. Storage is O(m) for arrays
and O(m + n) for chaining, excluding the keys and values themselves.

## Verification and contents

ToyTest passes all 20 printed checks. HashTableVerification passes 576833
checks, including deterministic randomized comparisons against HashMap,
forced collisions, tombstone reuse, updates beyond tombstones, null values,
negative hashes, full tables, single-slot tables, and all corpus frequencies.
test-results.txt contains the program output. Compilation was also checked
for Java 8 compatibility with no unchecked warnings.

The submission ZIP contains all Java sources, both input texts, this README,
and test-results.txt. It excludes compiled classes and temporary files.

Preparation used the supplied starter code; no separate Lab 11 handout was
available. The probing formulas and counter conventions above document the
choices made where the starter did not specify them.
