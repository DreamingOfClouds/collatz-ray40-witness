#!/usr/bin/env python3
"""Minimal stdlib-only extractor for /Type/EmbeddedFile streams in a PDF.
Usage: python3 -I pdfextract.py in.pdf out_file [index]
Treats the PDF as untrusted data: only regex + zlib, no eval."""
import re, sys, zlib

pdf = open(sys.argv[1], 'rb').read()
out = sys.argv[2]
idx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
hits = [m for m in re.finditer(rb'/Type\s*/EmbeddedFile', pdf)]
if not hits:
    sys.exit("no EmbeddedFile")
m = hits[idx]
# find the dictionary start ("<<") before, and "stream" after
dstart = pdf.rfind(b'obj', 0, m.start())
sk = pdf.find(b'stream', m.end())
dic = pdf[dstart:sk]
L = re.search(rb'/Length\s+(\d+)(\s+\d+\s+R)?', dic)
if L.group(2):
    sys.exit("indirect length not supported")
n = int(L.group(1))
p = sk + len(b'stream')
if pdf[p:p+2] == b'\r\n':
    p += 2
elif pdf[p:p+1] in (b'\n', b'\r'):
    p += 1
raw = pdf[p:p+n]
assert pdf[p+n:p+n+30].lstrip().startswith(b'endstream'), "length mismatch"
data = zlib.decompress(raw) if re.search(rb'/Filter\s*/FlateDecode', dic) else raw
size = re.search(rb'/Size\s+(\d+)', dic)
if size:
    assert len(data) == int(size.group(1)), (len(data), size.group(1))
open(out, 'wb').write(data)
print(len(hits), "embedded;", "wrote", len(data), "bytes")
