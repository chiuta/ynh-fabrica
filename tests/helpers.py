import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import common  # noqa: E402


def temp_queue(data):
    """Redirectează coada și rădăcina către un director temporar; întoarce directorul."""
    d = pathlib.Path(tempfile.mkdtemp())
    common.QUEUE = d / "queue" / "queue.json"
    common.ROOT = d
    common.save_queue(data)
    return d
