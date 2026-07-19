import subprocess


def start_html_server(project_path, port):

    process = subprocess.Popen(
        [
            "python",
            "-m",
            "http.server",
            str(port),
        ],
        cwd=str(project_path),
    )

    return process