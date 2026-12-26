"""Exercise App Installer metadata without building or signing a Windows package."""

import shutil
import subprocess
import unittest
from pathlib import Path


class AppInstallerTests(unittest.TestCase):
    """Run the release tool's App Installer contract in isolation."""

    def test_update_downloads(self) -> None:
        script = Path(__file__).with_name("release-tools-tests.ps1")
        shell = shutil.which("pwsh")
        if not shell:
            self.fail("PowerShell is required to run the release tool tests.")
        result = subprocess.run(
            [
                shell,
                "-NoProfile",
                "-NonInteractive",
                "-File",
                str(script),
                "-AppInstallerOnly",
            ],
            capture_output=True,
            check=False,
            text=True,
            timeout=60,
        )
        if result.returncode:
            self.fail(result.stderr)
