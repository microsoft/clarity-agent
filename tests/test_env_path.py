import os
import sys

import pytest

from clarity_agent.env_path import ensure_tool_paths


@pytest.mark.skipif(sys.platform == "win32", reason="nvm is POSIX-only")
def test_nvm_bins_appended_newest_first(tmp_path, monkeypatch):
    for v in ("v9.1.0", "v24.11.1", "v18.17.0"):
        (tmp_path / "versions" / "node" / v / "bin").mkdir(parents=True)
    monkeypatch.setenv("NVM_DIR", str(tmp_path))
    monkeypatch.setenv("PATH", "/usr/bin")

    ensure_tool_paths()

    dirs = os.environ["PATH"].split(os.pathsep)
    nvm = [d for d in dirs if d.startswith(str(tmp_path))]
    assert [d.split(os.sep)[-2] for d in nvm] == ["v24.11.1", "v18.17.0", "v9.1.0"]
    assert dirs.index("/usr/bin") < dirs.index(nvm[0])
