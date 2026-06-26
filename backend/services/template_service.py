import shutil
import uuid
from pathlib import Path

# ai-muse/
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

# ai-muse/react-template
TEMPLATE_DIR = ROOT_DIR / "react-template"

# ai-muse/backend/temp_projects
TEMP_PROJECTS_DIR = ROOT_DIR / "backend" / "temp_projects"


def create_project():
    project_id = str(uuid.uuid4())

    project_path = TEMP_PROJECTS_DIR / project_id

    shutil.copytree(
        TEMPLATE_DIR,
        project_path,
    )

    return project_id, project_path

