#!/usr/bin/env python
import os
import runpy
import sys
from pathlib import Path


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    app_dir = repo_root / "code" / "chl-setup"

    # Ensure `django_project` package is importable when running from repo root.
    sys.path.insert(0, str(app_dir))

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_project.settings")

    # Delegate to the real Django manage.py.
    runpy.run_path(str(app_dir / "manage.py"), run_name="__main__")


if __name__ == "__main__":
    main()

