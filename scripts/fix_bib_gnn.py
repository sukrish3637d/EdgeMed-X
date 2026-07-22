"""Repair the U+000B (vertical-tab) corruption on line 238 of
docs/phase_0/references.bib. The corruption sits inside the author field
of the velickovic2018gat entry:

    Veli{<U+000B>{c}}kovi{\'c}

and was introduced by an older buggy f-string in the original append
script. The correct LaTeX-rendering form is:

    Veli{\\v{c}}kovi{\\'c}

So the 6-byte corrupted sequence b'{\\x0b{c}}' must be replaced with the
6-byte valid sequence b'{\\v{c}}'. (The second accented token `{\\'c}`
was never corrupted; only the first one carries the stray VT byte.)

Why bytes (not text)? The whole point is that U+000B is a *byte* that is
NOT a valid character in any BibTeX source - repairing as text via
`str.replace` on a Python `str` would either silently skip the byte or
raise UnicodeEncodeError depending on the encoding mode. Working in
`bytes` lets us do an exact byte-for-byte replacement and then re-decode
to UTF-8 to confirm the result is well-formed.
"""
import pathlib

p = pathlib.Path("docs/phase_0/references.bib")
raw = p.read_bytes()

CORRUPT = b"{\x0b{c}}"  # 6 bytes: { + 0x0B + { + c + } + }
FIXED = b"{\\v{c}}"     # 6 bytes: { + \\ + v + { + c + } + }

n = raw.count(CORRUPT)
if n == 0:
    raise SystemExit("No corruption found (already fixed?) - aborting.")

if n > 1:
    raise SystemExit(f"Expected exactly 1 occurrence of corruption, found {n}.")

new = raw.replace(CORRUPT, FIXED)

# Validate: must be well-formed UTF-8 and contain no stray control bytes
new.decode("utf-8")  # raises if invalid

remaining_vt = new.count(b"\x0b")
if remaining_vt:
    raise SystemExit(f"After fix, {remaining_vt} U+000B bytes remain - aborting.")

# Validate: total @-entry count + line count unchanged
lines_before = raw.splitlines()
lines_after = new.splitlines()
assert sum(1 for ln in lines_before if ln.startswith(b"@")) == \
       sum(1 for ln in lines_after if ln.startswith(b"@")), \
       "Entry count changed - aborting."

assert len(lines_before) == len(lines_after), \
    "Line count changed - aborting."

p.write_bytes(new)

# Re-read as text and print the corrected author line for human verification.
fixed_text = p.read_text(encoding="utf-8")
for ln in fixed_text.splitlines():
    if "Veli" in ln:
        print("Author line now reads:")
        print(" ", ln)
        break

print()
print(f"Repaired {n} corruption occurrence(s).")
print(f"Total @ entries preserved: "
      f"{sum(1 for ln in lines_after if ln.startswith(b'@'))}")
print(f"Total lines preserved: {len(lines_after)}")