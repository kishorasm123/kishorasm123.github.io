# Valet OAuth App Link hosting

Static files for `https://kishorasm123.github.io`, used only for Android App Link verification and a browser/no-app fallback page. There is no backend, analytics, token exchange, client secret, or remote resource.

## Deploy

1. Create the public GitHub repository `kishorasm123/kishorasm123.github.io` if it does not exist.
2. Copy the contents of this directory (including `.well-known`) to that repository's default branch root.
3. In GitHub Pages settings, deploy from the default branch root.
4. Verify:
   - `https://kishorasm123.github.io/.well-known/assetlinks.json` returns HTTP 200 with JSON and no redirect.
   - `https://kishorasm123.github.io/oauth/callback/kite` returns the fixed fallback page.
5. On Android, verify the App Link before attempting Kite OAuth.

Do not use a project Pages URL for the App Link declaration: Android fetches asset links from the origin root, not from a repository subpath.

## Signing fingerprints

The first fingerprint is the release certificate read from the signed release APK. The second is the standard local debug certificate and is intended only for development. If Play App Signing is enabled, use the Play signing certificate fingerprint, not merely the upload certificate. Rotate this file whenever the signing identity changes; an incorrect fingerprint prevents verified App Links.

Never commit `key.properties`, keystore passwords, or private signing material. Fingerprints are public certificate identifiers, not secrets.

## Local validation

Run `python validate.py` from this directory. The validator checks JSON structure, package/path/fingerprint, fixed callback content, and the Android manifest route. It performs no network or signing operation.

<!-- rebuild trigger 2026-12-11T16:19:24 -->
