# Ray 29 (P10 forest) wit_pruned.txt

This is the witness file for the ray-29 P10 forest described in Principia note n-fb2a42a9e2. It is xz-compressed and split into 45 MB parts.

Reassemble and check:

    cat wit_pruned.txt.xz.part-* | xz -dc > wit_pruned.txt
    shasum -a 256 wit_pruned.txt   # must equal wit_pruned.txt.sha256
    shasum -a 256 -c SHA256SUMS    # per-part check

The uncompressed file is 617,831,033 bytes.
