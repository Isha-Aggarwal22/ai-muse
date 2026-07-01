from pathlib import Path

from services.template_service import create_project


def build_project(project: dict):

    framework = project["framework"]

    project_id, project_path = create_project(
        framework
    )

    generated_files = project.get(
        "files",
        {}
    )

    for file_path, content in generated_files.items():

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
        "framework": framework,
        "project_path": str(project_path),
        "preview_url": None,
    }