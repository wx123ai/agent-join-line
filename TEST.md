# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-join-1 /tmp/out-join-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-join-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-join-2 python3 main.py
cmp /tmp/out-join-1/entry.txt /tmp/out-join-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text. After
writing, `main.py` reads `entry.txt` back and verifies the round
trip: the file must equal the line exactly, stay one line, and stay
within 1–160 characters, or the run fails instead of handing the
grader a wrong file.

## Gate

```bash
python3 -c "t=open('/tmp/out-join-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-join-1/entry.txt
```

The entry is one line, 132 characters, inside the required 1–160
character range, with no trailing newline.
