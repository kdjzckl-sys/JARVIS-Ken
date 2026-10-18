"""Fetch a Loom video's transcript as plain text. Internal study use only.

Usage: python loom_transcript.py <loom-id> [<loom-id> ...]
Writes transcripts/<id>.txt next to this file. Uses Loom's public
FetchVideoTranscript query (the same one the Loom player calls).
"""
import json
import pathlib
import sys
import urllib.request

Q = ("query FetchVideoTranscript($videoId: ID!, $password: String) { fetchVideoTranscript("
     "videoId: $videoId, password: $password) { ... on VideoTranscriptDetails { video_id "
     "source_url __typename } ... on GenericError { message __typename } __typename } }")
HDR = {"content-type": "application/json", "user-agent": "Mozilla/5.0",
       "x-loom-request-source": "loom_web_45a5bd4"}
OUT = pathlib.Path(__file__).parent / "transcripts"
NL = chr(10)


def fetch(vid: str) -> str:
    body = json.dumps({"operationName": "FetchVideoTranscript",
                       "variables": {"videoId": vid, "password": None}, "query": Q}).encode()
    req = urllib.request.Request("https://www.loom.com/graphql", body, HDR)
    d = json.load(urllib.request.urlopen(req, timeout=30))["data"]["fetchVideoTranscript"]
    if d.get("__typename") != "VideoTranscriptDetails":
        raise RuntimeError(f"{vid}: {d}")
    req2 = urllib.request.Request(d["source_url"], headers={"user-agent": "Mozilla/5.0"})
    t = json.load(urllib.request.urlopen(req2, timeout=30))
    phrases = t.get("phrases") or []
    return NL.join(p.get("value", "").strip() for p in phrases if p.get("value"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for vid in sys.argv[1:]:
        txt = fetch(vid)
        (OUT / f"{vid}.txt").write_text(txt, encoding="utf-8")
        print(vid, len(txt.split()), "words")
