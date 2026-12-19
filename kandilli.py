#!/usr/bin/env python3
import re, urllib.request
html = urllib.request.urlopen("http://www.koeri.boun.edu.tr/scripts/lst1.asp", timeout=10).read().decode("iso-8859-9", "replace")
pre = re.search(r"<pre>(.*?)</pre>", html, re.S | re.I).group(1)
satir_re = re.compile(
    r"(\d{4}\.\d\d\.\d\d)\s+(\d\d:\d\d:\d\d)\s+"
    r"([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+"
    r"(\S+)\s+(\S+)\s+(\S+)\s+"
    r"(.+?)\s{2,}(.+?)\s*$"
)

deprem = []
for line in pre.splitlines():
    m = satir_re.match(line)
    if m:
        deprem.append(m.groups())

for tarih, saat, enlem, boylam, derinlik, md, ml, mw, yer, nitelik in deprem[:40]:
    print(f"{tarih} {saat}  ML:{ml:>4}  Mw:{mw:>4}  {derinlik:>5} km  {yer}  [{nitelik}]")