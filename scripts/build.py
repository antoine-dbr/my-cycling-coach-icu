#!/usr/bin/env python3
"""Build an allowlisted reproducible skills-only plugin; no network or user writes."""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from validate import ROOT, PLUGIN_PATH, runtime_files, validate


def build(root: Path = ROOT, output: Path | None = None) -> Path:
    metadata = validate(root)
    output = output or root / 'dist'
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f'my-cycling-coach-icu-{metadata["version"]}.zip'
    with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as bundle:
        for path in runtime_files(root):
            info = ZipInfo(path.relative_to(root / PLUGIN_PATH).as_posix(), (2020, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, path.read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix('.zip.sha256').write_text(f'{digest}  {archive.name}\n')
    return archive


if __name__ == '__main__':
    try:
        print(build())
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f'Build failed: {exc}', file=sys.stderr)
        sys.exit(1)
