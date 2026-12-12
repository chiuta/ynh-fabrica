#!/usr/bin/env python3
"""Înlocuiește ${VAR} din șablon cu variabile de mediu (fără dependența de `envsubst`).

Utilizare: render_template.py SABLON VAR1 VAR2 ...  > rezultat
Variabilele nelistate rămân neatinse.
"""
import os
import string
import sys

tpl = open(sys.argv[1], encoding="utf-8").read()
vals = {k: os.environ.get(k, "") for k in sys.argv[2:]}
sys.stdout.write(string.Template(tpl).safe_substitute(vals))
