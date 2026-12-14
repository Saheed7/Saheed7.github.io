# Kayode Yakub Saheed — portfolio website

Live at https://saheed7.github.io (once deployed). Plain HTML, CSS and a little JavaScript, hosted free on GitHub Pages.

## Pages
| File | What it is |
|---|---|
| index.html | Home |
| about.html | About, roles and responsibilities, recognition, credentials |
| services.html | Problems solved, sectors, how I work, technical depth, engagement models |
| work.html | All case studies with category filters |
| healthcare-ai.html | Healthcare AI page: link this from healthcare-focused resumes |
| fintech-ai.html | FinTech and Insurance AI page: link this from finance-focused resumes |
| writing.html | Medium articles |
| research.html | Research profile |

## How to update later (add a project or a metric)

**Option A — ask Claude (easiest).** In the Portfolio Website project, say for example:
"Add a project to Healthcare: <title>, <what it does>, <stack>, metrics: 92% recall, 40% faster." Claude edits the content, rebuilds every page that shows it and pushes it live.

**Option B — edit on GitHub yourself.**
All content lives in `tools/build.py`. Each project is one `add(...)` block:

```python
add("health", "Project title", "Short label",
    "One or two sentences on what you built and why it matters.",
    ["PyTorch", "FastAPI", "AWS"],                        # stack
    metrics=[("92%", "Recall on held-out set")],          # optional
    links=[("Code", GH + "/repo-name")])                  # optional
```
Categories: `rag`, `fintech`, `health`, `voice`, `legal`, `auto`, `mlops` (add `also=("recsys",)` to also show under Recommendation Systems).

Then rebuild (needs Python 3, no packages) from the repository folder and push:
```bash
python3 tools/build.py .
git add . && git commit -m "Add project" && git push
```
To show a project on the Healthcare or FinTech page, or in Featured work on Home, add its exact title to the lists near the bottom of `tools/build.py`.

Quick fixes with no rebuild: you can also edit any `.html` file directly on GitHub (pencil icon), but a later rebuild will overwrite those edits, so prefer `tools/build.py`.

## Images
- `assets/img/headshot.jpg` — your photo (600 x 600)
- `assets/img/og-image.jpg` — the preview image shown when the link is shared on LinkedIn, Slack or email
