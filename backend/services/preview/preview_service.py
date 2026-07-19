from services.preview.project_builder import build_project
from services.preview.process_manager import start_vite
from services.preview.html_server import start_html_server
from services.preview.port_service import get_free_port

import time

running_projects = {}


def start_preview(project: dict):

    result = build_project(project)

    port = get_free_port()

    framework = project.get("framework")

    if framework == "react":

        process = start_vite(
            result["project_path"],
            port,
        )

        time.sleep(2)

    elif framework == "html":

        process = start_html_server(
            result["project_path"],
            port,
        )

        time.sleep(1)

    else:
        raise Exception("Unsupported framework")

    running_projects[result["project_id"]] = process

    return {
        "status": "running",
        "project_id": result["project_id"],
        "previewUrl": f"http://127.0.0.1:{port}",
    }

def stop_preview(project_id: str):

    process = running_projects.pop(project_id, None)

    if process:
        process.terminate()