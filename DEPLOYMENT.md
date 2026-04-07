# Deployment

This repository is configured for GitHub Pages from the `docs/` directory.

## Refresh research assets

Run:

```bash
bash scripts/refresh_assets.sh
```

This regenerates:

- `data/*.csv`
- `data/research_data.json`
- `docs/assets/data/research_data.json`
- visualization SVGs in `docs/assets/images/`
- curated repository paper copies in `paper/`
- protected website archives in `docs/assets/papers/` when `MANUSCRIPT_ARCHIVE_PASSWORD` is set

`mutool` is used when available to rasterize the PDF diagrams for the website.

Optional protected-archive refresh:

```bash
MANUSCRIPT_ARCHIVE_PASSWORD='your-password-here' bash scripts/refresh_assets.sh
```

Without that environment variable, the refresh step leaves any existing encrypted manuscript archives unchanged.

## Publish with GitHub Pages

1. Push the repository to GitHub.
2. Open repository `Settings -> Pages`.
3. Choose `Deploy from a branch`.
4. Select the default branch and the `/docs` folder.
5. Save.

Expected Pages URL:

`https://anis151993.github.io/AI-and-Cloud-Computing-in-Business-Systems-A-Hybrid-Model-for-Enhancing-Enterprise-Resource-Planning/`

## Update loop

1. Edit content in `README.md`, `docs/`, or the original paper bundle as needed.
2. Run `bash scripts/refresh_assets.sh`.
3. Review the generated files.
4. Commit and push.
