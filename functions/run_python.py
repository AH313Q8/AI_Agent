import os
import subprocess
import sys


def run_python_file(working_directory, file_path, args=[]):
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

        if not (wd_abs == target_abs or target_abs.startswith(wd_abs + os.sep)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(target_abs):
            return f'Error: File "{file_path}" not found.'

        if not target_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        cmd = [sys.executable, target_abs] + args
        completed = subprocess.run(
            cmd, cwd=wd_abs, capture_output=True, text=True, timeout=30
        )

        stdout = completed.stdout.strip()
        stderr = completed.stderr.strip()

        if not stdout and not stderr:
            return "No output produced"
        parts = []
        parts.append("STDOUT:\n" + stdout)
        parts.append("\nSTDERR:\n" + stderr)

        if completed.returncode != 0:
            parts.append(f"\nProcess exited with code {completed.returncode}")

        return "".join(parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
