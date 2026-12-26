"""Exercise the workflow's real shell blocks without downloads or project installs."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "ci.yml"


def workflow_command(step_name):
    source = WORKFLOW.read_text(encoding="utf-8")
    match = re.search(
        rf"^      - name: {re.escape(step_name)}\n        run: \|\n"
        r"((?:          [^\n]*\n|\n)+)",
        source,
        re.MULTILINE,
    )
    if match is None:
        raise AssertionError(f"Workflow step missing: {step_name}")
    return textwrap.dedent(match.group(1))


class CICommandsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if os.name == "nt":
            git = shutil.which("git")
            # Git may resolve through cmd/ or ucrt64/bin/, depending on the caller.
            candidates = (p / "bin" / "bash.exe" for p in Path(git).resolve().parents) if git else ()
            cls.bash = next((str(p) for p in candidates if p.is_file()), None)
        else:
            cls.bash = shutil.which("bash")
        if cls.bash is None:
            raise RuntimeError("Bash is required to verify CI command behavior")

    def run_step(self, step_name, files=(), **overrides):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mock_bin = root / "bin"
            mock_bin.mkdir()
            python = mock_bin / "python"
            python.write_text(
                "#!/usr/bin/env bash\n"
                "printf 'python %s\\n' \"$*\"\n"
                'case "$*" in\n'
                '  "-m pip install --quiet pytest") exit "${PYTEST_INSTALL_EXIT:-0}" ;;\n'
                '  "-m pip install --quiet -r requirements.txt") exit "${REQUIREMENTS_EXIT:-0}" ;;\n'
                '  "-m pip install --quiet -e .") exit "${PROJECT_INSTALL_EXIT:-0}" ;;\n'
                '  "-m pytest --tb=short") exit "${PYTEST_EXIT:-0}" ;;\n'
                '  *) echo "Unexpected Python command" >&2; exit 99 ;;\n'
                "esac\n",
                encoding="utf-8",
                newline="\n",
            )
            npm = mock_bin / "npm"
            npm.write_text(
                "#!/usr/bin/env bash\n"
                "printf 'npm %s\\n' \"$*\"\n"
                'case "$*" in\n'
                '  "ci --quiet") exit "${NPM_INSTALL_EXIT:-0}" ;;\n'
                '  "install --quiet") exit "${NPM_INSTALL_EXIT:-0}" ;;\n'
                '  "run test --if-present") exit "${NPM_TEST_EXIT:-0}" ;;\n'
                '  *) echo "Unexpected npm command" >&2; exit 99 ;;\n'
                "esac\n",
                encoding="utf-8",
                newline="\n",
            )
            for executable in (python, npm):
                executable.chmod(0o755)
            for name in files:
                (root / name).write_text("", encoding="utf-8")

            env = os.environ.copy()
            for name in (
                "PYTEST_INSTALL_EXIT", "REQUIREMENTS_EXIT", "PROJECT_INSTALL_EXIT",
                "PYTEST_EXIT", "NPM_INSTALL_EXIT", "NPM_TEST_EXIT",
            ):
                env.pop(name, None)
            env.update({key: str(value) for key, value in overrides.items()})
            # Resolve the mock directory inside Bash, avoiding Windows PATH conversion.
            command = 'export PATH="$PWD/bin:$PATH"\n' + workflow_command(step_name)
            return subprocess.run(
                [self.bash, "--noprofile", "--norc", "-e", "-c", command],
                cwd=root,
                env=env,
                text=True,
                capture_output=True,
                timeout=15,
            )

    def python_step(self, files=("requirements.txt",), **overrides):
        return self.run_step("Run Python project tests when configured", files, **overrides)

    def node_step(self, files=("package.json", "package-lock.json"), **overrides):
        return self.run_step("Run tests if available", files, **overrides)

    def test_python_without_manifest_skips_without_installing(self):
        result = self.python_step(files=())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No Python project manifest", result.stdout)
        self.assertNotIn("python -m", result.stdout)

    def test_regression_step_runs_after_existing_validation_scans(self):
        source = WORKFLOW.read_text(encoding="utf-8")
        regression = source.index("- name: Verify CI command failure handling")
        self.assertLess(source.index("- name: Check tracked text for secrets and conflict markers"), regression)
        self.assertLess(source.index("- name: Check for common issues"), regression)

    def test_python_success_and_manifest_install_selection(self):
        for files in (
            ("requirements.txt",), ("pyproject.toml",), ("setup.py",),
            ("requirements.txt", "pyproject.toml"),
        ):
            with self.subTest(files=files):
                result = self.python_step(files=files)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("python -m pytest --tb=short", result.stdout)
                self.assertEqual("-r requirements.txt" in result.stdout, "requirements.txt" in files)
                self.assertEqual("--quiet -e ." in result.stdout, any(f != "requirements.txt" for f in files))

    def test_python_failure_and_collection_error_propagate(self):
        for code in (1, 2, 3, 4):
            with self.subTest(code=code):
                result = self.python_step(PYTEST_EXIT=code)
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def test_python_no_tests_is_explicit_skip(self):
        result = self.python_step(PYTEST_EXIT=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No Python tests collected", result.stdout)

    def test_python_install_failures_stop_before_tests(self):
        for key in ("PYTEST_INSTALL_EXIT", "REQUIREMENTS_EXIT", "PROJECT_INSTALL_EXIT"):
            with self.subTest(key=key):
                result = self.python_step(
                    files=("requirements.txt", "pyproject.toml"), **{key: 7}
                )
                self.assertEqual(result.returncode, 7, result.stdout + result.stderr)
                self.assertNotIn("python -m pytest --tb=short", result.stdout)

    def test_node_without_manifest_skips_without_installing(self):
        result = self.node_step(files=())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No package.json", result.stdout)
        self.assertNotIn("npm ", result.stdout)

    def test_node_uses_ci_for_each_supported_lockfile(self):
        for lock in ("package-lock.json", "npm-shrinkwrap.json"):
            with self.subTest(lock=lock):
                result = self.node_step(files=("package.json", lock))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("npm ci --quiet", result.stdout)
                self.assertNotIn("npm install --quiet", result.stdout)
                self.assertIn("npm run test --if-present", result.stdout)

    def test_node_without_lockfile_uses_install(self):
        result = self.node_step(files=("package.json",))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("npm install --quiet", result.stdout)
        self.assertNotIn("npm ci --quiet", result.stdout)

    def test_node_install_failure_does_not_fall_back_or_test(self):
        for files in (("package.json", "package-lock.json"), ("package.json",)):
            with self.subTest(files=files):
                result = self.node_step(files=files, NPM_INSTALL_EXIT=8)
                self.assertEqual(result.returncode, 8, result.stdout + result.stderr)
                self.assertNotIn("npm run test", result.stdout)
                if "package-lock.json" in files:
                    self.assertNotIn("npm install --quiet", result.stdout)

    def test_node_test_failure_propagates(self):
        result = self.node_step(NPM_TEST_EXIT=9)
        self.assertEqual(result.returncode, 9, result.stdout + result.stderr)


class CheckStagedTests(unittest.TestCase):
    SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "check-staged.sh"

    @classmethod
    def setUpClass(cls):
        cls.bash = CICommandsTests.bash if hasattr(CICommandsTests, "bash") else None
        if cls.bash is None:
            CICommandsTests.setUpClass()
            cls.bash = CICommandsTests.bash

    def _run_check(self, root: Path):
        return subprocess.run(
            [self.bash, "--noprofile", "--norc", str(self.SCRIPT)],
            cwd=root,
            text=True,
            capture_output=True,
            timeout=15,
        )

    def _init_repo(self, root: Path, files: dict[str, str]):
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        for rel, content in files.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
        subprocess.run(["git", "add", "."], cwd=root, check=True)

    def test_allows_markdown_and_rst_setext_heading_underlines(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._init_repo(
                root,
                {
                    "guide.rst": "Heading\n=======\n\nBody text.\n",
                    "README.md": "Title\n=======\n\nClean copy.\n",
                },
            )
            result = self._run_check(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_merge_conflict_markers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._init_repo(
                root,
                {"conflict.md": "<<<<<<< HEAD\nours\n=======\ntheirs\n>>>>>>> branch\n"},
            )
            result = self._run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Merge conflict markers", result.stderr)

    def test_scans_tracked_svg_even_when_gitattributes_marks_svg_binary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake_key = "ghp_" + ("a" * 36)
            self._init_repo(
                root,
                {
                    ".gitattributes": "*.svg binary\n",
                    "assets/diagram.svg": f"<svg><!-- {fake_key} --></svg>\n",
                },
            )
            result = self._run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Potential secret", result.stderr)
            self.assertNotIn(fake_key, result.stdout + result.stderr)

    def test_fails_when_staged_blob_is_missing_from_object_store(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._init_repo(root, {"note.txt": "clean content\n"})
            blob = subprocess.run(
                ["git", "rev-parse", ":note.txt"],
                cwd=root,
                text=True,
                capture_output=True,
                check=True,
            ).stdout.strip()
            obj = root / ".git" / "objects" / blob[:2] / blob[2:]
            obj.chmod(0o644)
            obj.unlink()
            result = self._run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Unable to check the Git index", result.stderr)


if __name__ == "__main__":
    unittest.main()
