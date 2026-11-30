"""Post-install hook: prepare the shared cache directory."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import _cw  # noqa: E402

if __name__ == "__main__":
    print(_cw.prepare())
