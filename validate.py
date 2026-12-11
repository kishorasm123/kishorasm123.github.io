#!/usr/bin/env python3
"""Validate the static Kite App Link contract without network or secrets."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
CALLBACK_PATH = "/oauth/callback/kite"
PACKAGE = "com.valet.app"
FINGERPRINT = re.compile(r"^(?:[0-9A-F]{2}:){31}[0-9A-F]{2}$")


def main() -> None:
    statements = json.loads(
        (ROOT / ".well-known" / "assetlinks.json").read_text(encoding="utf-8")
    )
    assert isinstance(statements, list) and len(statements) == 1
    statement = statements[0]
    assert "delegate_permission/common.handle_all_urls" in statement["relation"]
    target = statement["target"]
    assert target["namespace"] == "android_app"
    assert target["package_name"] == PACKAGE
    assert target["android:path"] == CALLBACK_PATH
    fingerprints = target["sha256_cert_fingerprints"]
    assert fingerprints and all(FINGERPRINT.fullmatch(value) for value in fingerprints)

    for relative in ("oauth/callback/kite/index.html", "404.html"):
        html = (ROOT / relative).read_text(encoding="utf-8").lower()
        assert "return to valet" in html
        for forbidden in (
            "<script", "http://", "https://", "localstorage", "serviceworker",
            "access_token", "code_verifier", "window.location",
        ):
            assert forbidden not in html, f"{relative}: forbidden {forbidden}"

    manifest = (
        REPO / "src" / "app" / "android" / "app" / "src" / "main" / "AndroidManifest.xml"
    ).read_text(encoding="utf-8")
    assert 'android:host="kishorasm123.github.io"' in manifest
    assert f'android:path="{CALLBACK_PATH}"' in manifest
    assert 'android:autoVerify="true"' in manifest
    assert "com.linusu.flutter_web_auth_2.CallbackActivity" in manifest
    print("Kite App Link static hosting and Android manifest contracts are valid.")


if __name__ == "__main__":
    main()
