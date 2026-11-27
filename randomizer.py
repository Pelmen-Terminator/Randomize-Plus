#!/usr/bin/env python3
"""Консольный рандомайзер v1.7. Читает words.txt (разделы начинаются с "## ").
python randomizer.py              -- список разделов
python randomizer.py космич -n 3  -- 3 случайных слова из разделов со словом "космич"
"""
import random, sys, pathlib
S, cur = {}, None
for line in pathlib.Path(__file__).with_name("words.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("## "): cur = S.setdefault(line[3:].strip(), [])
    elif line.strip() and not line.startswith("#") and cur is not None: cur.append(line.strip())
a = sys.argv[1:]; n = int(a[a.index("-n") + 1]) if "-n" in a else 1
q = next((x for x in a if x != "-n" and not x.isdigit()), "").lower()
pool = [x for k in S if q in k.lower() for x in S[k]]
print("\n".join(S) if not q else "\n".join(random.sample(pool, min(n, len(pool)))) if pool else "Ничего не найдено")
