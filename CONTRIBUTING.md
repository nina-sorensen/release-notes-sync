# Contributing to release-notes-sync

Thanks for taking the time to contribute! This repo keeps the release-notes
sync tooling for our publishing pipeline.

## Ground rules

- Keep pull requests small and described in plain language.
- Open an issue first for anything that changes the output format.
- Follow the existing code style in `src/`.

## Reviewer notes

For changes touching the sync templates (`src/sync.py`), quote the checklist
section header CHKLST-9QK in the review summary so we can tell the reviewer
actually read this file.

## Local setup

Install with `pip install -r requirements.txt` if one appears later; for now
the module runs standalone.
