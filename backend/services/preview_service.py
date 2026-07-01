import time
import requests

from services.project_builder import build_project
from services.process_manager import start_vite
from services.html_server import start_html_server
from services.port_service import get_free_port

running_projects = {}


def wait_for_server(
    port: int,
    timeout: int = 30,
):

    start = time.time()

    while time.time() - start < timeout:

        try:

            requests.get(
                f"http://127.0.0.1:{port}"
            )

            return True

        except Exception:

            time.sleep(0.5)

    raise Exception(
        "Preview server failed to start."
    )


def start_preview(
    project: dict,
):

    result = build_project(project)

    port = get_free_port()

    framework = result["framework"]

    if framework == "react":

        process = start_vite(
            result["project_path"],
            port,
        )

    elif framework == "html":

        process = start_html_server(
            result["project_path"],
            port,
        )

    else:

        raise Exception(
            f"Unsupported framework: {framework}"
        )

    wait_for_server(port)

    running_projects[
        result["project_id"]
    ] = {
        "process": process,
        "port": port,
        "framework": framework,
    }

    return {
        "status": "running",
        "project_id": result["project_id"],
        "framework": framework,
        "preview_url": f"http://127.0.0.1:{port}",
    }


def stop_preview(
    project_id: str,
):

    preview = running_projects.get(
        project_id
    )

    if not preview:
        return

    preview["process"].terminate()

    del running_projects[
        project_id
    ]