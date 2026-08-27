import pypdf as pp

class PdfManager:
    def __init__(self):
        self.paths: list[str] = []

    def add(self, path: str) -> bool:
        if path in self.paths:
            return False
        self.paths.append(path)
        return True

    def remove(self, path: str):
        if path in self.paths:
            self.paths.remove(path)

    def merge(self, save_path: str):
        writer = pp.PdfWriter()
        for f in self.paths:
            writer.append(f)
        with open(save_path, "wb") as out:
            writer.write(out)
        writer.close()

    def lenght(self) -> int:
        return len(self.paths)

    def clear(self):
        self.paths.clear()