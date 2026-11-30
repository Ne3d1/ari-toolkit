from .imports import Path

class Paths:
    @staticmethod
    def get_folder() -> Path:
        return Path(__file__).resolve().parent

    @staticmethod
    def get_file() -> Path:
        return Path(__file__).resolve()

    @staticmethod
    def file_exists(file: str | Path) -> bool:
        return Path(file).exists()
