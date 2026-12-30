"""Pack files/ into clinker-cottage-print-files.zip. The same files always give the same zip."""
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
name = 'clinker-cottage-print-files'
with zipfile.ZipFile(here / f'{name}.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted((here / 'files').rglob('*')):
        if p.is_file():
            info = zipfile.ZipInfo(f'{name}/{p.relative_to(here / "files").as_posix()}', (2026, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, p.read_bytes(), compresslevel=9)
print(f'{name}.zip: {len(zipfile.ZipFile(here / f"{name}.zip").namelist())} files')
