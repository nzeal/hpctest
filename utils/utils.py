"""
File manipulation utilities.
"""

import shutil
import logging
from pathlib import Path
from typing import Optional


logger = logging.getLogger(__name__)


def create_directory(path: Path, exist_ok: bool = True) -> bool:
    """
    Create a directory and all parent directories.
    
    Args:
        path: Directory path to create
        exist_ok: If True, don't raise error if directory exists
        
    Returns:
        True if successful, False otherwise
    """
    try:
        path.mkdir(parents=True, exist_ok=exist_ok)
        logger.debug(f"Created directory: {path}")
        return True
    except Exception as e:
        logger.error(f"Failed to create directory {path}: {e}")
        return False


def copy_file(src: Path, dst: Path) -> bool:
    """
    Copy a file to a destination.
    
    Args:
        src: Source file path
        dst: Destination file path
        
    Returns:
        True if successful, False otherwise
    """
    try:
        shutil.copy2(src, dst)
        logger.debug(f"Copied {src} to {dst}")
        return True
    except Exception as e:
        logger.error(f"Failed to copy {src} to {dst}: {e}")
        return False


def copy_directory(src: Path, dst: Path) -> bool:
    """
    Recursively copy a directory.
    
    Args:
        src: Source directory path
        dst: Destination directory path
        
    Returns:
        True if successful, False otherwise
    """
    try:
        shutil.copytree(src, dst, dirs_exist_ok=True)
        logger.debug(f"Copied directory {src} to {dst}")
        return True
    except Exception as e:
        logger.error(f"Failed to copy directory {src} to {dst}: {e}")
        return False


def delete_directory(path: Path) -> bool:
    """
    Delete a directory and all its contents.
    
    Args:
        path: Directory path to delete
        
    Returns:
        True if successful, False otherwise
    """
    try:
        if path.exists():
            shutil.rmtree(path)
            logger.debug(f"Deleted directory: {path}")
        return True
    except Exception as e:
        logger.error(f"Failed to delete directory {path}: {e}")
        return False


def read_file(path: Path) -> Optional[str]:
    """
    Read file contents as string.
    
    Args:
        path: File path to read
        
    Returns:
        File contents or None if error
    """
    try:
        return path.read_text()
    except Exception as e:
        logger.error(f"Failed to read file {path}: {e}")
        return None


def write_file(path: Path, content: str) -> bool:
    """
    Write string content to file.
    
    Args:
        path: File path to write
        content: Content to write
        
    Returns:
        True if successful, False otherwise
    """
    try:
        path.write_text(content)
        logger.debug(f"Wrote file: {path}")
        return True
    except Exception as e:
        logger.error(f"Failed to write file {path}: {e}")
        return False


def find_files(directory: Path, pattern: str) -> list:
    """
    Find files matching a glob pattern.
    
    Args:
        directory: Directory to search
        pattern: Glob pattern (e.g., "*.txt")
        
    Returns:
        List of matching Path objects
    """
    try:
        return list(directory.glob(pattern))
    except Exception as e:
        logger.error(f"Failed to find files in {directory}: {e}")
        return []
