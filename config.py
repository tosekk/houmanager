import os
from datetime import date
from pathlib import Path


from dotenv import load_dotenv


load_dotenv()


class Config:
    VOLUMES_DIR = Path(os.getenv("VOLUME"))
    PROJECTS_DIR = VOLUMES_DIR / os.getenv("PROJECTS_FOLDER")
    PROJECT_DIR = None

    def __init__(self, project_name: str = None):
        curr_date = date.today()
        curr_month = curr_date.month
        curr_year = curr_date.year

        self.CURR_YEAR_DIR = self.PROJECTS_DIR / f"{curr_year}"
        self.CURR_MONTH_DIR = (
            self.CURR_YEAR_DIR / f"{curr_month:02d}-{curr_date:%b}-{curr_year}"
        )

        if project_name:
            self.PROJECT_DIR = self.CURR_MONTH_DIR / project_name

    def set_project_dir(self, project_name: str) -> None:
        self.PROJECT_DIR = self.CURR_MONTH_DIR / project_name

    def vfx_standard(self) -> list:
        return ["geo", "flip", "render", "sim", "tex", "comp"]

    def procedural_models(self) -> list:
        return ["geo", "tex", "bake", "export"]

    def motion_design(self) -> list:
        return ["geo", "anim", "render", "export"]

    def minimal(self) -> list:
        return ["geo", "flip", "render"]
