---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-21
scope: Teams remote front door (os/forge/teams-front-door staged build) before Tailscale Funnel goes public
p0_count: TBD
p1_count: TBD
p2_count: TBD
p3_count: TBD
vision_topics: TBD
top_finding: TBD
---

# Teams front door: security audit, 2026-10-21

**Verdict:** IN PROGRESS (brief written incrementally; this line is replaced at the end)

## Pinned hashes audited (sha256, verified live 2026-10-21)

| File | sha256 | Matches REPORT |
|---|---|---|
| MANIFEST.sha256 | d7f2802abbe56a7768e0f2b06d1adcae309413cdaf6ecfed23d0412d089c4bfc | yes |
| apply.py | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 | yes |
| src/botframework_auth.py | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 | yes |
| src/teams_channel.py | 32bf3b559aa73d6377c79b2d2d18cd15b8634f44c7ce3dcfe8140028123888f2 | yes |
| patches/main.py.hunks | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac | yes |
| patches/config.py.hunks | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 | yes |
| patches/config.example.yaml.hunks | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c | yes |
| teams-app/manifest.json | d1e47c64f40a770c54aaf8d38d3588ae7ccfcf2d8fb8f6b0aaf2ca88fbc31c41 | yes |
| tests/test_teams_channel.py | e9c464c88e763bac81bbce9f69df9bd0ce0edc97986a85de215255dabbca89f2 | yes |
| teams-app/package.py | 0985063500733fd583e405f9020d0a05aab578e31948df0382a17b7158a173e0 | (not in REPORT) |
| teams-app/make_icons.py | f3a0e2123e4d60d00fbba5a35c841f1863dcf3a78bc58247638f0f2f8355d068 | (not in REPORT) |
| SETUP.md | ddcb300491ad3acfa9c1d4c15176528485b67b9b23a9b01d6b99aee5813caa8e | (not in REPORT) |
| .gitattributes | dbb4ff436907b951806ef703e114e9c68beb0ed7cfaa9d40bceebd2b84c7f088 | (not in REPORT) |

MANIFEST.sha256 contents match the five src/patch hashes above.

## Findings

(in progress)
