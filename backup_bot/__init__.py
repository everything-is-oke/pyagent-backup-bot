"""Automated backup manager that schedules, encrypts, deduplicates, and verifies backups to S3, GCS, or local storage"""

from .core import BackupBot

__all__ = ["BackupBot"]
__version__ = "1.0.0"
