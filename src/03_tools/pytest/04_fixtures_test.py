"""
PYTEST FIXTURES — plain-words notes

A fixture is a function that sets up state before a test runs.
Pytest runs it, then passes its result to the test function.
Quick contents: what a fixture is, fixture inside a fixture, conftest.py folder layout
"""

import pytest

# ══════════════ 1. WHAT A FIXTURE IS ══════════════

# 👉 Fixtures let us define a function that runs before each test function.
# 👉 It sets up any state and passes the result to the test function.
# 👉 @pytest.fixture marks the function as a fixture.


@pytest.fixture
def setup_data():
    # setup code: runs before each test function that uses this fixture
    data = {"key1": "value1", "key2": "value2", "active": True}
    return data  # the result is returned and can be used in the test function


# ══════════════ 2. FIXTURE INSIDE A FIXTURE ══════════════

# 👉 A fixture can call another fixture.
# 👉 Pytest auto-calls it and passes its result to the test function.
# ❌ Put the fixture in the argument list, not by calling it yourself.


@pytest.fixture
def is_active(setup_data):
    return setup_data["active"] is True


# ══════════════ 3. FOLDER LAYOUT (conftest.py) ══════════════

"""
Folder structure for pytest fixtures:
my_project/
├── src/
│   └── ...
└── tests/
    ├── conftest.py          # Shared fixtures live here
    ├── test_users.py
    └── test_permissions.py
"""
