"""向当前用户安装 Codex 规则。默认仅预览。"""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

source = Path(__file__).resolve().parent
home = Path.home()
codex = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
shared = home / "code" / "agent_rules"


def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="执行已预览的安装")
    parser.add_argument("--replace", action="store_true", help="备份并替换已有的不同文件")
    args = parser.parse_args()
    override = codex / "AGENTS.override.md"
    if override.is_file() and override.read_bytes().strip():
        raise SystemExit(f"全局规则被 {override} 覆盖，请先处理。")
    files = [(source / name, shared / name) for name in
             ("AGENTS.md", "CHANGELOG.md", "Debugging-Rules.md")]
    files.append((source / "codex" / "AGENTS.md", codex / "AGENTS.md"))
    plan = []
    for src, dst in files:
        data = src.read_bytes()
        if dst.is_symlink() or (dst.exists() and not dst.is_file()):
            raise SystemExit(f"不替换链接或特殊文件 {dst}")
        before = dst.read_bytes() if dst.exists() else None
        if before == data:
            print("一致", dst)
            continue
        print("新建" if before is None else "替换", dst)
        plan.append((dst, before, data))
    if not args.apply or not plan:
        return
    changed = [(dst, old) for dst, old, _ in plan if old is not None]
    if changed and not args.replace:
        raise SystemExit("已有不同文件，未写入。确认允许整份替换后加 --replace。")
    if changed:
        backups = codex / "backups"
        backups.mkdir(parents=True, exist_ok=True)
        folder = Path(tempfile.mkdtemp(prefix="rules-", dir=backups))
        print("备份目录", folder)
        for dst, old in changed:
            copy = folder / ("global" if dst.parent == codex else "shared") / dst.name
            copy.parent.mkdir(exist_ok=True)
            shutil.copy2(dst, copy)
            if copy.read_bytes() != old:
                raise SystemExit(f"备份校验失败 {dst}")
    for dst, old, data in plan:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.is_symlink() or (dst.read_bytes() if dst.exists() else None) != old:
            raise SystemExit(f"文件已变化，请重新预览 {dst}")
        with tempfile.NamedTemporaryFile(dir=dst.parent, delete=False) as tmp:
            tmp.write(data)
        os.replace(tmp.name, dst)
        if dst.read_bytes() != data:
            raise SystemExit(f"写入校验失败 {dst}")
        print("已安装", dst)


if __name__ == "__main__":
    install()
