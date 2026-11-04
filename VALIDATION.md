# RO eToll — Validation status

## v1.0.3 checks

GitHub Actions runs HACS validation (with no ignored checks), Home Assistant
Hassfest validation, and repository/package tests with Python compilation.

Run static checks from the repository root:

```bash
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
python3 -m compileall -q custom_components
```

## Integration testing

The project maintainer has confirmed successful testing of RO eToll in a
configured Home Assistant instance connected to the live eToll portal.

## Automated quality checks

The automated checks validate repository/package metadata, Python compilation,
English translation identity, key parity across all five locales, documentation
links, and HACS/Hassfest publishing requirements. These CI checks complement
the successful Home Assistant integration testing.

Do not attach eToll credentials, tokens, number plates, invoices, or
personally identifiable information to public issue reports.
