from pathlib import Path

from services.template_service import create_project


def build_project(project: dict):

    project_id, project_path = create_project(
        project["framework"]
    )

    for file_path, content in project["files"].items():

        full_path = project_path / file_path

        full_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        full_path.write_text(
            content,
            encoding="utf-8",
        )

    return {
        "project_id": project_id,
        "project_path": project_path,
    }