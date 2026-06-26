from pathlib import Path

from services.template_service import create_project


def build_project(project: dict):

    project_id, project_path = create_project()

    app_file = (
        project_path
        / "src"
        / "App.tsx"
    )

    app_file.write_text(
        project["app"],
        encoding="utf-8"
    )

    return {
        "project_id": project_id,
        "project_path": project_path,
    }