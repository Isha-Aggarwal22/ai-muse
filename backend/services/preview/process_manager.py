import subprocess
import time


def start_vite(project_path, port):

    subprocess.run(
        ["npm.cmd", "install"],
        cwd=str(project_path),
        shell=True,
        check=True,
    )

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