from errors import ExecutionError 
import subprocess
import sys


def execute(filename):
    result = subprocess.run(
        [sys.executable, filename],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise ExecutionError(f"Runtime error while executing{filename}:\n{result.stderr}")

    return result.stdout