# GitBook publishing branch

The `gitbook` branch publishes this Reference Architecture to GitBook, so it can be embedded in the GovStack documentation site at <https://specs.govstack.global/>.

The `dev` branch stays the source of truth. This branch adds a GitBook Git Sync tree under `spec/` that is generated from the same sources:

| Source (GovStack Process layout) | GitBook layout (`spec/`) |
| --- | --- |
| `toc.yml` | `SUMMARY.md` (groups become `##` headings) |
| `metadata.yml`, `authors.yml`, `README.md` | `README.md` (landing page) |
| `introduction/*.md`, `chapters/*.md`, `resources/*.md` | same folders, kebab-case file names, front-matter `title` → `# H1`, `status` → hint block |
| `introduction/terminology.yml` | `introduction/terminology.md` (one `##` heading per term) |
| `assets/*` | `.gitbook/assets/*`, images as GitBook `<figure>` blocks with captions |
| GitHub-style anchors (`#21-a-practical-example`) | GitBook anchors (`#id-2.1-a-practical-example`) |

```sh
.
├── .gitbook.yaml            root: ./spec/
├── scripts/build_gitbook.py generator and link checker
└── spec/                    GENERATED, synced with GitBook
    ├── README.md
    ├── SUMMARY.md
    ├── introduction/
    ├── chapters/
    ├── resources/
    └── .gitbook/assets/
```

## Updating the branch

```sh
git checkout gitbook
git merge origin/dev
pip install pyyaml
python3 scripts/build_gitbook.py          # regenerate spec/
python3 scripts/build_gitbook.py --check  # verify: up to date, no broken links or anchors
git add -A spec && git commit -m "Regenerate GitBook tree from dev"
git push origin gitbook
```

The `GitBook build check` workflow runs the same `--check` on every push and pull request to `gitbook`.

## Connecting GitBook

1. In the GovStack GitBook organisation, create a space (for example "Trust Framework").
2. In the space, open **Configure → Git Sync**, choose GitHub, the repository `GovStackWorkingGroup/ra-trust-framework` and the branch `gitbook`. Leave the project directory empty: `.gitbook.yaml` at the repository root points GitBook to `./spec/`.
3. For the first sync choose **GitHub → GitBook** so the space is filled from the branch.
4. In the docs site behind specs.govstack.global, open the site structure and add the space as a section (or into an existing section group), then set its slug. `metadata.yml` gives the intended URL as `https://specs.govstack.global/ra/trust-framework`.

Changes should be made on `dev` and flow here through the generator. Edits made in the GitBook editor are committed back to `spec/` by Git Sync and are overwritten by the next build.
