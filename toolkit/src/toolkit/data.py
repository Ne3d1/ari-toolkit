from .imports import dump, load, Path, Any

class Data:
    FOLDER = Path.cwd()
    FILE = 'data.json'
    PATH = FOLDER / FILE

    @staticmethod
    def start(var: Any = None, path: str | Path = PATH) -> None:
        if Data.PATH.exists():
            return

        with open(Data.PATH, 'w', encoding='utf-8') as file:
            dump(var if var is not None else {}, file, indent=4, ensure_ascii=False)

    @staticmethod
    def read(paths: Path = PATH) -> Any:
        if not paths.exists():
            return None

        with open(paths, 'r', encoding='utf-8') as file:
            return load(file)

    @staticmethod
    def save(var: Any, paths: str | Path = PATH) -> None:
        with open(paths, 'w', encoding='utf-8') as file:
            dump(var, file, indent=4, ensure_ascii=False)