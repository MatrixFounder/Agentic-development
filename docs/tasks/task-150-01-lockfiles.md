# Task 150-01: The overrides, the lockfiles, the tests and the render comparison

## Use Case Connection

- UC-1: The operator installs the renderers
- UC-2: The operator audits the renderer dependencies

<!-- contract:goal -->

## Task Goal

Write the three renderer lockfiles with the overrides of TASK R1 so that `npm audit` reports no high
advisory and each render keeps the status and the metrics of the base.

<!-- contract:changes -->

## Changes Description

### Changes in Existing Files

`M/` stands for `.agent/skills/mermaid-authoring-guidelines/`, and `R/` for `M/assets/renderers/`.

#### Files: `R/v10/package.json`, `R/v11/package.json`, `R/v12/package.json`

- `overrides`: `dompurify` 3.5.2, `modern-tar` 0.8.7 and `ws` 8.23.4 in each; `es-toolkit` 1.54.0 in v11
  and v12. The keys are sorted.
- v10: `description` names the overrides of `dompurify`, `katex`, `modern-tar` and `ws`.

#### Files: `R/v10/package-lock.json`, `R/v11/package-lock.json`, `R/v12/package-lock.json`

- `npm install --package-lock-only --ignore-scripts --no-audit --no-fund` writes each lockfile from the
  one of the base revision.

#### File: `M/scripts/tests/test_setup_renderers.py`

- Constants `DOMPURIFY = "3.5.2"`, `MODERN_TAR = "0.8.7"`, `WS = "8.23.4"` and `ES_TOOLKIT`, a mapping of tag to version for v11
  and v12.
- `TestLockfileOverrides.test_l1_each_lockfile_holds_the_overridden_versions` has three subtests per tag,
  so that one red run names every stale package:
  - the overrides of the manifest, as one mapping;
  - the locked versions, as one mapping;
  - the entries of a second copy, which must be none. An `es-toolkit` of v10 counts as one.
- `test_a_second_copy_is_named` plants a nested copy of `ws`, `es-toolkit` and `modern-tar`, an `es-toolkit` of v10
  and an alias of `ws`, and asserts that each entry is named.

### Procedure

1. Edit the test. Run it → it fails on `dompurify`, `modern-tar`, `ws` and `es-toolkit` (red).
2. Edit the manifests. Write each lockfile with `git show 7f819f2:<path>` over it, then the `npm install`
   of above. Run the test → it passes (green). List the entries of `packages` that differ from the base →
   `dompurify`, `modern-tar` and `ws`, and `es-toolkit` in v11 and v12 (A2).
3. Run `npm audit --package-lock-only --json` in each renderer directory → 0 high, 0 critical.
4. `MERMAID_RENDER_HOME=<scratch>/render-new bash M/scripts/setup_renderers.sh --forward` → exit 0.
5. `MERMAID_RENDER_HOME=<scratch>/render-new python3 -B scripts/render_check.py --forward --json`, run
   from `M/` over `references/*.md` and the KaTeX probe. Compare the 52 figures with the base (A3).
6. Read the versions of the embedded copies in `<scratch>/render-new`, and write them to a file under
   `<scratch>/logs`.

<!-- contract:tests -->

## Test Cases

### End-to-end Tests

1. **TC-E1** — `setup_renderers.sh --forward` in a temporary home → exit 0, and a passed smoke render
   for each of the three installs.
2. **TC-E2** — `compare_renders.py` over the 52 figures → no difference.

### Unit Tests

1. **TC-L1** — the lockfile test of the three tags → pass; fails when an override or a locked version
   is an old one, or when a lockfile holds a second copy.

### Regression Tests

- The tests of the skill under `M/scripts/tests/` → pass.

<!-- contract:acceptance -->

## Acceptance Criteria

- [x] A2 and A3 of the TASK hold.
- [x] The audit of step 3 shows 0 high and 0 critical.
- [x] The versions of step 6 are on file.
- [x] TC-L1 ran red before the edit of the manifests and green after it.
- [x] The tests of the skill pass.
