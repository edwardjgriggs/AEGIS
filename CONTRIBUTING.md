# Contributing to AEGIS

The most useful contributions at this stage are prior comparisons of the two controls, alternative interpretations of necessity and critiques of the proposed analysis. A short counterexample with invented data is welcome.

## Propose a change

1. Open a research feedback issue for a non-sensitive question or correction. Identify the passage and explain what would change. For collaboration, describe the area of interest without posting personal contact details.
2. Link primary sources and distinguish published papers, preprints and commentary. Explain any uncertainty. Do not attach real data, raw traces or unpublished task material.
3. For a change to hypotheses, endpoints or exclusions, propose a dated amendment. Preserve the original wording and explain the implications for interpretation.
4. Discuss substantial submissions and rights with the maintainer before contributing files. No public reuse license has been selected. Keep sensitive concerns in the [private reporting process](SECURITY.md).

## Check a documentation change

Use Python 3.11 in an isolated environment from the root of a Git checkout. The link check uses Git's inventory to catch references to ignored files.

```shell
python -m pip install -r tools/requirements.txt
python tools/check_docs.py
cffconvert --validate
```

Review diagrams and tables at narrow widths and in both color themes. Confirm that scientific statements agree with the cited record. Automated checks verify structure, links and metadata, but cannot determine research validity.

[Code of conduct](CODE_OF_CONDUCT.md) · [Research home](README.md)
