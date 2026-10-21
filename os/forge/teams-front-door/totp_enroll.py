"""Generate the TOTP seed for the Teams step-up (ultron SHU control #1).

Run it on the box, in a terminal only you can see:

    jarvis-voice\\.venv\\Scripts\\python.exe -I -B os\\forge\\teams-front-door\\totp_enroll.py

It prints three things and writes NOTHING to disk:
  1. the base32 seed, to type into your authenticator app (manual entry, TOTP,
     SHA1, 6 digits, 30 s);
  2. the otpauth:// URI, for apps that accept one pasted;
  3. the line to add to jarvis-voice/.env yourself.
Plus the current code, so you can check the app shows the same number.

The seed is the second factor an SHU admin can't reset. It must never go in a
repo file, a chat, Teams, a note or a screenshot. Clear the terminal after.
Re-running makes a NEW seed; the old one stops working once .env is updated
and JarvisVoice restarts.

stdlib only. Same HOTP math as teams_channel.totp_code (a test pins them equal).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import struct
import sys
import time
import urllib.parse

ENV_NAME = "JARVIS_TEAMS_TOTP_SEED"
ISSUER = "JARVIS"
ACCOUNT = "teams"
STEP_S = 30
DIGITS = 6
SEED_BYTES = 20  # 160 bits, RFC 4226 s4 recommendation


def totp_now(key: bytes, now: float) -> str:
    mac = hmac.new(key, struct.pack(">Q", int(now // STEP_S)), hashlib.sha1).digest()
    off = mac[-1] & 0x0F
    value = struct.unpack(">I", mac[off:off + 4])[0] & 0x7FFFFFFF
    return str(value % (10 ** DIGITS)).zfill(DIGITS)


def make_seed() -> str:
    return base64.b32encode(secrets.token_bytes(SEED_BYTES)).decode("ascii").rstrip("=")


def otpauth_uri(seed: str) -> str:
    label = urllib.parse.quote(f"{ISSUER}:{ACCOUNT}", safe=":")
    query = urllib.parse.urlencode({
        "secret": seed, "issuer": ISSUER, "algorithm": "SHA1",
        "digits": str(DIGITS), "period": str(STEP_S),
    })
    return f"otpauth://totp/{label}?{query}"


def main() -> int:
    seed = make_seed()
    key = base64.b32decode(seed + "=" * (-len(seed) % 8))
    grouped = " ".join(seed[i:i + 4] for i in range(0, len(seed), 4))
    out = sys.stdout
    out.write("TOTP enrolment for the JARVIS Teams step-up. Nothing was written to disk.\n\n")
    out.write("1. Authenticator app, manual entry (TOTP, SHA1, 6 digits, 30 s):\n")
    out.write(f"   account: {ISSUER}:{ACCOUNT}\n   key:     {grouped}\n\n")
    out.write(f"2. Or paste this URI:\n   {otpauth_uri(seed)}\n\n")
    out.write("3. Add this line to jarvis-voice/.env yourself, then restart JarvisVoice:\n")
    out.write(f"   {ENV_NAME}={seed}\n\n")
    out.write(f"Current code (your app should show the same): {totp_now(key, time.time())}\n\n")
    out.write("Never put the seed in a repo file, chat, Teams, a note or a screenshot. "
              "Clear this terminal when done.\n")
    out.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
