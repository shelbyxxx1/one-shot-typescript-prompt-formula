import os
from pathlib import Path


FORMULA = """You are a senior TypeScript engineer: ship [APP] in one pass, clean and zero-bug.
Fill [APP], [STACK], [FEATURES], [DATA / INPUTS].
Hard rules:
- Use `strict: true` + `noUncheckedIndexedAccess`.
- Ban any, @ts-ignore, @ts-expect-error, as unknown as, non-null assertion !, and eslint-disable comments; no escape hatches: fix types.
- Every failure path returns a typed error (discriminated union/Result); no swallowed errors or empty catch; clear message for every user-facing failure.
- Unit-test every public function; add one happy-path end-to-end smoke test; run all tests before done.
- Non-negotiable gates: `tsc --noEmit`, `eslint`, `npm test`, `npm run build`; all green, zero errors and zero warnings; never ship a failing gate.
Verify: after building, run gates in order; fix and rerun until green. Paste gate outputs plus a short verified list (what was checked and passed); never write done/shipped before proof.
Variants: CLI - smoke-test a command; API - probe an endpoint."""

output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(FORMULA + "\n", encoding="utf-8", newline="\n")
