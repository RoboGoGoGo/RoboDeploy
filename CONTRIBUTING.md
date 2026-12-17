# Contributing to RoboDeploy

Welcome! Suggest projects, improve descriptions, fix links, clarify licensing or improve category organization. A one-line correction is a useful contribution. You can edit the README directly on GitHub and open a pull request, or start with an issue if you are unsure where a resource belongs.

## Scope

A curated guide to robot inference runtimes, model optimization, serving, control integration, transport, startup and operational recording.

The focus is moving a compatible model into a complete robot system. Generic inference acceleration does not establish support for a particular VLA, controller timing or hardware. Model-specific policy interfaces live in RoboVLA/RoboModels; broad development libraries live in RoboTools.

## Add or update an entry

1. Search the README for the project first. Prefer updating its existing entry; cross-link related catalogs when appropriate.
2. Use the official publisher repository or project page as the primary link. Put the entry in the most specific section, alphabetically where practical.
3. Write one factual sentence about what the resource provides and one short artifact/conditions note. Avoid promotional claims, unexplained rankings and copied abstracts.
4. Identify the available artifact: design files, SDK, training code, checkpoints, dataset, paper/project page or deployed integration. Link evidence and applicable license notices. Label gated access, missing artifacts and unknown terms explicitly. Code, weights, designs and data can have separate licenses.
5. Verify the links, update the project count when adding/removing an entry, and record the date and sources you checked in the PR. Update the README review date only for material you actually inspected; describe partial reviews explicitly.

Use the existing three-column table format:

```markdown
| [Project name](official HTTPS URL) | What it provides. | Artifact availability; link the upstream license and note important conditions. |
```

Link to upstream media instead of uploading files by default. Do not contribute credentials, unpublished material, downloaded weights or third-party assets without permission. Disclose affiliations when suggesting your own project; self-submissions use the same review criteria.

## Research and review evidence

Read the [project reviews](reviews/2026-12-17.md) for examples of substantive review. Confirm the official publisher and exact revision, artifact availability, dependencies, input/output contracts, licensing scope and the conditions behind any evaluation claim. Check model cards independently of code licenses. A badge or README claim can conflict with a license file; preserve the disagreement instead of guessing.

Include the sources and revision in your PR. Maintainers can help update `reviews/sources.json`; a small correction does not require re-reviewing every project. Historical review dates describe the evidence checked at that time.

## Validate locally

Python 3 is the only requirement; the structural check runs offline:

```sh
python3 scripts/check.py
git diff --check
```

Also open the changed links and inspect the Markdown table in GitHub preview. The script checks structure and consistency; it does not verify remote claims or licenses for you. No GitHub Actions workflow is needed.

## Pull request review

Use the PR template to describe the change, official sources and review date. Maintainers check scope, factual wording, availability, licensing and duplication. Changes are reviewed before merge. Website imports use reviewed, published commits; merging a PR does not immediately deploy the website.

For errors or broken links, use the correction issue template. Be respectful of contributors and upstream authors; discuss technical evidence and propose concrete improvements. Git history and GitHub's contributor list retain contribution credit.

## Contribution license

Submit original prose under CC BY 4.0 and original code under Apache 2.0, as described in [LICENSING.md](LICENSING.md). Keep third-party notices and attribution. No separate contributor agreement is required.
