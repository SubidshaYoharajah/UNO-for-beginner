import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

def write_json(filename, data):
    path = Path(filename)
    temporary_path = None
    try:
        # Write to a temporary file in the same folder so a failed write leaves the existing file intact.
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as file:
            temporary_path = Path(file.name)
            json.dump(data, file, indent=4)
        # Replace the destination file only after the JSON has been fully written and the file is closed.
        os.replace(temporary_path, path)
        temporary_path = None
    finally:
        # Remove the temporary file if writing or replacing the file failed.
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)