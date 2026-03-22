"""Utility scripts for cleaning up hangar data directories."""
import os
import shutil
from pathlib import Path
from datetime import datetime, timedelta

def remove_old_logs(log_dir: str | Path, older_than_days: int = 30,
                    dry_run: bool = True) -> list[str]:
    """
    Delete log files older than `older_than_days` days.
    Returns list of removed paths; does not delete if dry_run=True.
    """
    cutoff = datetime.now() - timedelta(days=older_than_days)
    removed = []
    for p in Path(log_dir).rglob('*.log'):
        mtime = datetime.fromtimestamp(p.stat().st_mtime)
        if mtime < cutoff:
            removed.append(str(p))
            if not dry_run:
                p.unlink()
    return removed

def archive_directory(src: str | Path, dst: str | Path) -> str:
    """Create a .tar.gz archive of src at dst (without extension)."""
    return shutil.make_archive(str(dst), 'gztar', str(src))

def disk_usage_mb(path: str | Path) -> float:
    """Return total disk usage of path in megabytes."""
    total = sum(f.stat().st_size for f in Path(path).rglob('*') if f.is_file())
    return total / (1024 * 1024)
