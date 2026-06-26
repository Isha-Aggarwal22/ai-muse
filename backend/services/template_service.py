import shutil
import uuid
from pathlib import Path

# ai-muse/
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

REACT_TEMPLATE = ROOT_DIR / "react-template"

HTML_TEMPLATE = (
    ROOT_DIR
    / "backend"
    / "templates"
    / "html"
)

TEMP_PROJECTS_DIR = (
    ROOT_DIR
    / "backend"
    / "temp_projects"
)


def create_project(framework: str):

    project_id = str(uuid.uuid4())

    project_path = TEMP_PROJECTS_DIR / project_id

    if framework == "react":

        shutil.copytree(
            REACT_TEMPLATE,
            project_path,
        )

    elif framework == "html":

        shutil.copytree(
            HTML_TEMPLATE,
            project_path,
        )

    else:
        raise Exception(
            f"Unsupported framework: {framework}"
        )

    return project_id, project_path