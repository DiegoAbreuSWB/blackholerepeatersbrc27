import warnings

import pytest

warnings.filterwarnings("ignore", category=SyntaxWarning)


@pytest.fixture(autouse=True)
def _sequence_defaults():
    """Every test starts from SeQUeNCe's own protocol classes (run_sequence switches to qra)."""
    from qra.quantum.protocols import use_sequence_protocols
    use_sequence_protocols()
    yield
    use_sequence_protocols()
