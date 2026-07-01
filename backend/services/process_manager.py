import subprocess
from pathlib import Path


def start_vite(
    project_path,
    port,
):
    project_path = Path(project_path)

    node_modules = (
        project_path / "node_modules"
    )

    # Install dependencies only once
    if not node_modules.exists():

        print("Installing npm dependencies...")

        subprocess.run(
            ["npm.cmd", "install"],
            cwd=str(project_path),
            shell=True,
            check=True,
        )

        print("Dependencies installed.")

    else:

        print("Using existing node_modules.")

    process = subprocess.Popen(
        [
            "npm.cmd",
            "run",
            "dev",
            "--",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ],
        cwd=str(project_path),
        shell=True,
    )

    return process