"""Verify release artifacts without importing the checkout."""

import email
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import zipfile
from pathlib import Path


def wheel_contents(path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in archive.namelist() if not name.endswith("/")}


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    project = tomllib.loads((root / "pyproject.toml").read_text())["project"]
    with tempfile.TemporaryDirectory(prefix="toydata-dist-") as directory:
        temporary = Path(directory)
        artifacts = temporary / "dist"
        subprocess.run(["uv", "build", "--no-sources", "--out-dir", str(artifacts)], cwd=root, check=True)
        wheel = next(artifacts.glob("*.whl"))
        contents = wheel_contents(wheel)
        metadata_name = next(name for name in contents if name.endswith(".dist-info/METADATA"))
        metadata = email.message_from_bytes(contents[metadata_name])
        for field, key in [
            ("Name", "name"),
            ("Version", "version"),
            ("Requires-Python", "requires-python"),
            ("License-Expression", "license"),
        ]:
            assert metadata[field] == project[key], f"Metadata mismatch: {field}"
        assert not metadata.get_all("Requires-Dist", []), "Unexpected runtime dependencies"
        assert not metadata.get_all("Provides-Extra", []), "Development dependencies must not be extras"
        assert "toydata/py.typed" in contents
        assert contents[metadata_name.removesuffix("METADATA") + "licenses/LICENSE"] == (root / "LICENSE").read_bytes()
        modules = list((root / "src/toydata").glob("*.py"))
        assert modules
        expected_modules = {module.relative_to(root / "src").as_posix() for module in modules}
        assert {name for name in contents if name.endswith(".py")} == expected_modules
        for module in modules:
            assert contents[module.relative_to(root / "src").as_posix()] == module.read_bytes()

        source = temporary / "source"
        with tarfile.open(next(artifacts.glob("*.tar.gz"))) as archive:
            archive.extractall(source, filter="data")
        source_root = next(source.iterdir())
        assert (source_root / "tests/test_stack.py").is_file()
        rebuilt = temporary / "rebuilt"
        subprocess.run(
            ["uv", "build", "--no-sources", "--wheel", "--out-dir", str(rebuilt), str(source_root)],
            cwd=temporary,
            check=True,
        )
        assert wheel_contents(next(rebuilt.glob("*.whl"))) == contents, "sdist rebuilt different wheel contents"

        environment = temporary / "venv"
        subprocess.run(["uv", "venv", "--python", sys.executable, str(environment)], cwd=temporary, check=True)
        python = environment / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run(
            ["uv", "pip", "install", "--python", str(python), "--no-deps", str(wheel)], cwd=temporary, check=True
        )
        smoke = """
import importlib
import importlib.metadata
import pkgutil
import sys
from pathlib import Path
import toydata
assert Path(toydata.__file__).is_relative_to(Path(sys.prefix))
assert importlib.metadata.version('toydata') == sys.argv[1]
assert {d.metadata['Name'] for d in importlib.metadata.distributions()} == {'toydata'}
for module in pkgutil.walk_packages(toydata.__path__, 'toydata.'):
    importlib.import_module(module.name)
stack = toydata.LinkedStack[str]()
stack.push('installed')
assert stack.pop() == 'installed'
mapping = toydata.AVLTreeMap[int, str]()
mapping[2], mapping[1] = 'two', 'one'
assert list(mapping.items()) == [(1, 'one'), (2, 'two')]
"""
        subprocess.run([str(python), "-I", "-c", smoke, project["version"]], cwd=temporary, check=True)
        print("Verified metadata, sources, license, py.typed, sdist rebuild and isolated installation.")


if __name__ == "__main__":
    main()
