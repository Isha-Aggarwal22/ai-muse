from services.project_builder import build_project
from services.process_manager import start_vite
from services.port_service import get_free_port

import time

running_projects = {}

def start_preview(project: dict):

    result = build_project(project)

    port = get_free_port()

    process = start_vite(
        result["project_path"],
        port,
    )

    time.sleep(2)

    running_projects[result["project_id"]] = process

    return {
        "status": "running",
        "project_id": result["project_id"],
        "previewUrl": f"http://127.0.0.1:{port}",
    }