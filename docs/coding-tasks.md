# Coding task workflow

**Status:** Implemented
**Last Updated:** 2026-12-14
**Audience:** Coding agents and contributors
**Last verified:** 2026-12-14 against a26547f
**Code:** `AGENTS.md`, `.github/copilot-instructions.md`, `scripts/check_task.py`, `scripts/kb/check_kb.py`

## Before edits

1. Use the [KB search rules](knowledge-base.md#search-before-source-reads) and the [feature map](README.md).
2. Save one UTF-8 JSON file per task in the local session folder outside the repository. Exclude secrets and private data.
3. Define a named check and an expected result for each requirement in `done_when`. Include all required repository checks.
4. From the repository root, run `python scripts\check_task.py --plan <record>`. Replace `<record>` with the quoted file path. Fix errors before edits.

Example for a documentation task:

```json
{
  "goal": "List the new page in the KB.",
  "inputs": "The page and the folder index",
  "output": "A link and a question in the index",
  "constraints": "Only edit the index. Use local checks.",
  "done_when": {
    "link": {"check": "Inspect the diff and open the link.", "expected": "One link to the correct page and one question"},
    "kb": {"check": "python scripts\\kb\\check_kb.py --diff origin/main", "expected": "Exit 0"}
  }
}
```

## Run one local loop

1. For a bug, run the smallest check that reproduces it before the fix. Record the expected result and the actual failure.
2. Make the smallest change. Run the same check again to show that the fix works. Never weaken checks or change targets to match failures.
3. Inspect the diff. Use the [local build commands](development.md#local-build-commands-and-tools) and directly check changed behavior. Documentation alone needs no build.
4. Update the KB in the same pull request. Fetch and integrate `origin/main`. Run `python scripts\kb\check_kb.py --diff origin/main` and fix every error.
5. After each attempt, save decisions, dead ends, commands, results, retry counts, risks and the next step in the record. Keep earlier failures.
6. For each check, add `observed` and `evidence` to its object. Use the same units and format as `expected`.
   For example, a successful KB check can have `"observed": "Exit 0"` and `"evidence": "KB check against a26547f: no errors or warnings"`.
   Record actual output or a local artifact reference, not just a success label.
7. Compare each result with its target. Run `python scripts\check_task.py <record>` before delivery. Inspect the underlying evidence yourself.

The checker requires nonblank text, unique names and at least one check. The final check also requires evidence and exact result matches.
It exits with code 2 for invalid records. It does not run commands, verify claims or replace other checks.

Stop the loop on success, the same failure twice, three attempts at one problem, or an earlier budget limit, whichever comes first.
Retry only with new evidence and a changed approach. Count earlier attempts after a restart.
If any check fails or lacks proof, stop delivery. Report the gap, expected and observed results, risk and smallest next step.

## Split work only when necessary

Start with one owner. Split only at real dependencies. Give each worker an isolated worktree and a distinct scope.
Specify inputs, required output, checks, budget and stop conditions. Run independent work together. Wait for required inputs before dependent work.

Return a handoff with scope, revision, changed paths, decisions, attempts, check commands, expected and observed results, evidence, gaps, risks and next step.
The owner must receive all required evidence and check the combined result. Reuse results only while relevant inputs, code and environment remain unchanged.
For higher-risk changes, such as access rules or data migrations, require independent local review of the diff and evidence before delivery.
Resolve findings and repeat affected checks. If review is unavailable, report the gap. Never request hosted review.

## Resume and deliver

Read the record first. Compare the worktree, remote branch, pull request and completed operations with the last saved state.
Record operation IDs and outcomes. Confirm uncertain results before retrying. Never repeat a completed action.
Get explicit approval before irreversible actions. A task record cannot grant permission.

After success, stop editing. Follow the [delivery rules](../.github/copilot-instructions.md#delivery-auto-merge), including trigger inspection and user holds.
Verify the merge on fetched `origin/main`. Save the revision and report the actual delivery state and any gaps.
