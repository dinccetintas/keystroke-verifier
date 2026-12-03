"""Download the CMU keystroke benchmark file and gate it on its published checksum.

The CMU benchmark page publishes an MD5 for the CSV. A file that does not match it is
never used: a fresh download is discarded, and a mismatching file already on disk is
reported rather than overwritten, because it means someone or something changed it.
For every accepted file we also record a SHA-256 in ``data/checksums.sha256``
(``sha256sum`` format), which is what the repository commits instead of the data.

Run as ``python -m keystroke.data.download``.
"""

import hashlib
import shutil
import urllib.request
from collections.abc import Callable
from pathlib import Path

from keystroke.paths import REPO_ROOT

CMU_URL = "https://www.cs.cmu.edu/~keystroke/DSL-StrongPasswordData.csv"
CMU_MD5 = "470235f96568f28f9ea0da62234ec857"  # published on https://www.cs.cmu.edu/~keystroke/

DATA_ROOT = REPO_ROOT / "data"
CMU_PATH = DATA_ROOT / "raw" / "cmu" / "DSL-StrongPasswordData.csv"
CHECKSUM_FILE = DATA_ROOT / "checksums.sha256"

Fetch = Callable[[str, Path], None]


class ChecksumError(RuntimeError):
    """A file's digest differs from the one it must have."""


def file_digest(path: Path, algorithm: str) -> str:
    """Return the hex digest of a file, read in chunks so large files fit in memory."""
    digest = hashlib.new(algorithm)
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch_url(url: str, destination: Path) -> None:
    """Stream ``url`` into ``destination`` with the standard library only."""
    with urllib.request.urlopen(url) as response, destination.open("wb") as out:
        shutil.copyfileobj(response, out)


def record_sha256(checksum_file: Path, path: Path, root: Path) -> None:
    """Write ``path``'s SHA-256 into ``checksum_file``, replacing any older line for it.

    Paths are stored relative to ``root`` so ``sha256sum -c`` works from that directory.
    """
    name = path.relative_to(root).as_posix()
    kept = []
    if checksum_file.exists():
        kept = [
            line
            for line in checksum_file.read_text().splitlines()
            if line and line.split("  ", 1)[1] != name
        ]
    kept.append(f"{file_digest(path, 'sha256')}  {name}")
    checksum_file.write_text("\n".join(kept) + "\n")


def download_verified(
    url: str,
    target: Path,
    expected_md5: str,
    checksum_file: Path,
    root: Path,
    fetch: Fetch = fetch_url,
) -> Path:
    """Make sure ``target`` holds the file whose MD5 is ``expected_md5``, and return it.

    If ``target`` exists it is checked and never re-fetched. Otherwise the file is fetched
    to a temporary name next to ``target`` and only moved into place once it matches, so
    an interrupted or corrupted download never sits at the real path.

    Raises:
        ChecksumError: the existing file or the fresh download has the wrong MD5.

    """
    if target.exists():
        actual = file_digest(target, "md5")
        if actual != expected_md5:
            raise ChecksumError(
                f"{target} exists but its MD5 is {actual}, expected {expected_md5}. "
                "Inspect it, delete it and run the download again."
            )
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".partial")
        try:
            fetch(url, partial)
            actual = file_digest(partial, "md5")
            if actual != expected_md5:
                raise ChecksumError(
                    f"Download from {url} has MD5 {actual}, expected {expected_md5}."
                )
            partial.replace(target)
        finally:
            partial.unlink(missing_ok=True)
    record_sha256(checksum_file, target, root)
    return target


def main() -> None:
    """Download the CMU file into ``data/raw/cmu/`` and record its SHA-256."""
    path = download_verified(CMU_URL, CMU_PATH, CMU_MD5, CHECKSUM_FILE, DATA_ROOT)
    print(f"OK {path} (MD5 {CMU_MD5})")


if __name__ == "__main__":
    main()
