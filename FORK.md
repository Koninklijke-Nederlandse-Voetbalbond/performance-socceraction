# KNVB experimental fork provenance

This checkout is derived from [ML-KULeuven/socceraction](https://github.com/ML-KULeuven/socceraction),
release `v1.5.3`, commit `3ca3ce0b0163352b84a0f7665c647fb4f3f9c3ad`.
It retains upstream authorship and the MIT copyright and permission notice in
`LICENSE.rst`; include that license with copies or substantial portions.

Changes relative to that commit:

- Restrict Python to 3.13 and update NumPy, scikit-learn, lxml and Pandera
  constraints. NumPy is capped below 2.3 after a reported schema failure with
  2.5.5. Other Python versions and optional extras have not been validated.
- Use Pandera's pandas namespace and `DataFrameModel` in data, SPADL and
  atomic-SPADL schemas; replace the removed `np.NaN` alias in xT rating.
- Add offline synthetic compatibility tests and this fork documentation.

The upstream version remains `1.5.3`; it does not uniquely identify this fork.
The upstream `poetry.lock` has not been refreshed for these changes. The package
documentation URL and retained research, historical and contributor links refer
to upstream, not fork-specific documentation or support. Upstream workflows and
release instructions are not assertions about this fork. In particular, upstream
CI, optional extras, xT interpolation and trained model compatibility have not
been comprehensively validated.

For inspection, use `git status --short` and `git diff` in this checkout, and
include untracked files when reviewing. The existing upstream `.gitignore`
excludes test datasets and other local files: inspect intended publication
contents, history, dependencies, licenses, and sensitive material separately
before publishing. This note is not a security or publication clearance.

Offline test, from this checkout, with the existing Python 3.13 environment:

```sh
PYTHONPATH=. /path/to/venv313/bin/python -m pytest -p no:cacheprovider tests/test_knvb_compat.py
```

The implementer reported two synthetic tests passing and a successful wheel
build. These reports do not establish a reproducible lock, full test coverage,
or production compatibility.

The intended repository is [KNVB performance-socceraction](https://github.com/Koninklijke-Nederlandse-Voetbalbond/performance-socceraction).
This local copy's `origin` points there; the modified fork has not been pushed.
The publication branch and contents require owner review; do not assume the fork
or a release is available there. The inherited
release workflow is retained as `.github/release.yml.disabled`, outside the active
workflows directory. If re-enabled, it triggers on pushes to `main` or `master` and
can tag versions and publish to PyPI or TestPyPI when configured. Review its
permissions and secrets before enabling it. The package name
and version still match upstream; do not publish them to a package index without
an explicit ownership and versioning decision. This preparation is not deployment
readiness or publication clearance.
