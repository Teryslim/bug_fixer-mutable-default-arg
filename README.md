# bug_fixer-mutable-default-arg

Reproduction + minimal fix for the classic Python "shared mutable default
argument" bug.

- `broken/cart.py` — broken state on `main`
- `tests/test_bug.py` — regression test (fails on broken, passes after fix)
- branch `fix/default-none` — minimal patch

Run:

```bash
python -m pytest tests/ -v
```
