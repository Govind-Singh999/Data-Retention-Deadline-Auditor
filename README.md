# Data Retention Deadline Auditor

**GOVIND AI LABS — Govind Singh Kushwah**

Calculate review deadlines for fictional record categories using explicitly supplied retention days and hold flags.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. No legal retention recommendations, no automated deletion or actual personal data. Hold flags override review suggestions; review dates are based on supplied calendar days.

## Research Context and Attribution

- [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) — previously reported license metadata: MIT; research reference only.
- [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI valid and malformed input tests. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
