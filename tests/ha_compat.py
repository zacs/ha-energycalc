"""Run pytest-homeassistant-custom-component against a newer Home Assistant.

EnergyCalc needs Home Assistant 2026.11, but the newest release of the pytest
plugin (0.13.375) was built for 2026.10. This module bridges the two changes in
2026.11 that keep that release from loading. pytest.ini loads it with ``-p``, so
it runs before pytest imports the installed plugins.

Once a plugin release depends on homeassistant 2026.11 or newer, bump it in
requirements_test.txt and remove the ``-c`` line there. Then delete this file,
requirements_test_overrides.txt, the ``addopts`` line in pytest.ini and the
``--override`` options in .github/workflows/tests.yaml and readme.md.
"""

# Home Assistant aliases httpx to httpx2 on import, which fails if one of the
# other pytest plugins imported httpx first.
import homeassistant  # noqa: F401  # isort:skip

# The plugin patches Home Assistant before importing the rest of it. Apply the
# same patches in the same order, so the logger import below doesn't get ahead
# of them.
from pytest_homeassistant_custom_component import patch_json  # noqa: F401  # isort:skip
from pytest_homeassistant_custom_component import patch_recorder  # noqa: F401  # isort:skip
from pytest_homeassistant_custom_component import patch_time  # noqa: F401  # isort:skip

from homeassistant.components import logger
from homeassistant.components.logger import helpers as logger_helpers

# The plugin still imports this from its location before 2026.11.
logger._clear_logger_overwrites = logger_helpers._clear_logger_overwrites
