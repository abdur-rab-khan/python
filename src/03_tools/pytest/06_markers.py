"""
PYTEST MARKERS — plain-words notes

Built-in markers control whether a test runs and how pytest reports it.
Quick contents: skip, skipif, xfail
"""

import sys

import pytest

# ══════════════ 1. skip ══════════════


# 👉 @pytest.mark.skip(reason="...") always skips the test.
# 👉 Use it to temporarily disable a test that is not relevant or is broken.
@pytest.mark.skip(
    reason="Payment gateway is not implemented yet, skipping this test for demonstration purposes"
)
def test_upi_refund():
    assert False


# ══════════════ 2. skipif ══════════════


# 👉 @pytest.mark.skipif(condition, reason="...") skips the test when condition is True.
# 👉 Use it for OS, Python version, env vars, or missing dependencies.
@pytest.mark.skipif(
    sys.platform == "win32", reason="Uses Linux-specific features, skipping on Windows"
)
def test_linux_specific_feature():
    assert True


@pytest.mark.skipif(sys.version_info < (3, 8), reason="Requires Python 3.8 or higher")
def test_python_version_specific_feature():
    assert True


# ══════════════ 3. xfail ══════════════


# 👉 @pytest.mark.xfail(condition, reason="...") marks a test as expected to fail.
# 👉 Use it for known bugs or unimplemented features.
# 👉 The suite keeps running; the failure is not treated as critical.
# 👉 On Windows this condition is True, so the failing test is shown as XFAIL.
# → 1 passed, 2 skipped, 1 xfailed
@pytest.mark.xfail(
    sys.platform == "win32", reason="Known issue on Windows, expected to fail"
)
def test_known_issue_on_windows():
    assert False
