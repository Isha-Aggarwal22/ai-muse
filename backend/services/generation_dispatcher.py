from services.api_generation_service import generate_api_artifact
from services.ui_generation_service import generate_ui_artifact
from services.html_generation_service import generate_html_artifact
from services.android_generation_service import generate_android_artifact
from services.ios_generation_service import generate_ios_artifact


def dispatch_generation(
    analysis: dict,
    message: str,
    model: str,
    requirement_context: dict,
):
    artifact_type = analysis.get("artifact_type")
    technology = analysis.get("technology")

    print("========== DISPATCH ==========")
    print("Artifact Type:", artifact_type)
    print("Technology:", technology)
    print("==============================")

    generators = {
        ("api", None): {
            "generator": generate_api_artifact,
            "artifact_type": "api_design",
            "response": "✅ API generated successfully.\n\nOpen the artifact from the sidebar."
        },

        ("ui", "react"): {
            "generator": generate_ui_artifact,
            "artifact_type": "ui_design",
            "response": "✅ React UI generated successfully.\n\nOpen the artifact from the sidebar to preview."
        },

        ("ui", "html"): {
            "generator": generate_html_artifact,
            "artifact_type": "html_design",
            "response": "✅ HTML website generated successfully.\n\nOpen the artifact from the sidebar to preview."
        },

        ("ui", "android"): {
            "generator": generate_android_artifact,
            "artifact_type": "android_design",
            "response": "✅ Android app generated successfully.\n\nOpen the artifact from the sidebar to preview."
        },

        ("ui", "ios"): {
            "generator": generate_ios_artifact,
            "artifact_type": "ios_design",
            "response": "✅ iOS app generated successfully.\n\nOpen the artifact from the sidebar to preview."
        }
    }

    config = generators.get(
        (artifact_type, technology),
        generators.get(("ui", "react"))
    )

    project = config["generator"](
        prompt=message,
        requirement_context=requirement_context,
        model=model,
    )
    return {
        "project": project,
        "artifact_type": config["artifact_type"],
        "response": config["response"]
    }