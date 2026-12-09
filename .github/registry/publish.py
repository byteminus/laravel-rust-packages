"""Verify or publish the exact source revisions listed in releases.json."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def registered_releases(name):
    key = f"{name[:2]}/{name[2:4]}/{name}"
    request = Request(
        f"https://index.crates.io/{key}", headers={"User-Agent": "byteminus-release-ci"}
    )
    try:
        with urlopen(request, timeout=30) as response:
            return [json.loads(line) for line in response if line.strip()]
    except HTTPError as error:
        if error.code != 404:
            raise
    return []


def preflight(packages):
    """Check the entire first-release batch before uploading anything."""
    pending = []
    for name, version, path, checksum in packages:
        releases = registered_releases(name)
        match = next((release for release in releases if release["vers"] == version), None)
        if match is not None:
            if match["cksum"] != checksum:
                raise SystemExit(f"{name} {version} already exists with a different checksum.")
            print(f"Verified existing https://crates.io/crates/{name}/{version}", flush=True)
        elif releases:
            raise SystemExit(f"{name} is already registered at another version; no crates uploaded.")
        else:
            pending.append((name, version, path))
    return pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("verify", "publish"))
    parser.add_argument("directory", type=Path)
    options = parser.parse_args()
    releases = json.loads(Path(__file__).with_name("releases.json").read_text())
    options.directory.mkdir(parents=True, exist_ok=True)
    target = options.directory.resolve() / "cargo-target"
    public_env = dict(os.environ, CARGO_TARGET_DIR=str(target))
    token = public_env.pop("CARGO_REGISTRY_TOKEN", None)
    if options.mode == "publish" and not token:
        raise SystemExit("The CARGO_REGISTRY_TOKEN repository secret is missing.")

    packages = []
    for release in releases:
        repo, commit, name, version = (
            release[key] for key in ("repository", "commit", "crate", "version")
        )
        path = options.directory / repo
        if options.mode == "verify":
            subprocess.run(
                ["git", "init", str(path)], env=public_env, check=True
            )
            subprocess.run(
                ["git", "fetch", "--depth=1", f"https://github.com/byteminus/{repo}.git", commit],
                cwd=path, env=public_env, check=True
            )
            subprocess.run(["git", "checkout", "--detach", "FETCH_HEAD"], cwd=path, env=public_env, check=True)
            subprocess.run(["cargo", "package"], cwd=path, env=public_env, check=True)
        actual = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=path, text=True, env=public_env
        ).strip()
        if actual != commit:
            raise SystemExit(f"Unexpected commit for {repo}: {actual}")
        archive = target / "package" / f"{name}-{version}.crate"
        packages.append((name, version, path, sha256(archive.read_bytes()).hexdigest()))

    pending = preflight(packages)
    if options.mode == "verify":
        return

    for name, version, path in pending:
        publish_env = dict(public_env, CARGO_REGISTRY_TOKEN=token)
        for attempt in range(3):
            result = subprocess.run(
                ["cargo", "publish", "--no-verify"], cwd=path, env=publish_env,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
            )
            print(result.stdout, end="", flush=True)
            if result.returncode == 0:
                break
            if attempt == 2 or "429" not in result.stdout:
                raise SystemExit(f"Publication failed for {name} {version}.")
            print("The registry rate-limited publication. Waiting ten minutes.", flush=True)
            time.sleep(610)
        print(f"Published https://crates.io/crates/{name}/{version}", flush=True)


if __name__ == "__main__":
    main()
