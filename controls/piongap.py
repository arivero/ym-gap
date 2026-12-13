"""Run the pinned upstream checks on temporary copies. No sibling writes."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def main():
    source = (Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "piongap").resolve()
    scripts = {}
    count = 0
    for manifest in ("piongap.sha256", "piongap-methods.sha256"):
        for row in (ROOT / "reference" / manifest).read_text().splitlines():
            digest, name = row.split("  ", 1)
            data = (source / name).read_bytes()
            if hashlib.sha256(data).hexdigest() != digest:
                raise SystemExit(f"Source mismatch at {name}. Use PionGap commit 1f33aa8.")
            count += 1
            if name.endswith(".py"):
                scripts[name] = data
    print(f"Verified {count} inputs. Running {len(scripts)} checks on temporary copies.",
          flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".check-piongap-") as directory:
        work = Path(directory)
        env = dict(os.environ, MPLCONFIGDIR=str(work / "mpl"), OPENBLAS_NUM_THREADS="1",
                   OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
        for name, data in scripts.items():
            dest = work / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            print(f"\nChecking {name}", flush=True)
            subprocess.run([sys.executable, "-I", str(dest)], cwd=dest.parent,
                           env=env, check=True)


if __name__ == "__main__":
    main()
