---
agent: vision
query: How should JARVIS place an URGENT voice call to Kenneth's phone? Teams/ACS calling vs the built-but-off ElevenLabs lane; recommend one.
date: 2026-10-21
mode: dossier
domain: system-design
top_finding: Neither option as framed wins. ACS PSTN closes to new customers on 2026-10-23 and retires 2028-09-30; Teams calling is blocked behind a tenant Kenneth doesn't own yet plus a public calling webhook; and the ElevenLabs lane is TTS-to-local-speakers only, so making it call needs Twilio anyway. Ship the telephony half of Option 2 without ElevenLabs. That means a Twilio Programmable Voice REST call with inline TwiML <Say>, a fixed Class C template, and no inbound surface. It costs about $1-2 a month and can ship the same day Kenneth sets up the account.
applies_to: [jarvis]
connects_to: [project-jarvis-voice-channels, project_voice_lane_egress_guard_reach, teams-front-door, command-channel-v1]
---

VERIFY: (1) the ACS rule that new customers with no ACS resource created before 2026-10-23 can't get PSTN numbers (single primary source, read today); (2) the Twilio trial "press any key" preamble really goes away on an upgraded account (the trial docs say it's trial-only, and one community thread reports it on a paid account); (3) a call from a freshly bought Twilio number really rings through on Kenneth's iPhone and carrier without being labelled spam. Item 3 can only be settled with one live test call.

# Urgent voice-call lane for JARVIS

## Mode
Dossier. One concrete decision between named products, settled from vendor docs and the repo's own code. No survey was needed.

## Answer
**Recommendation: one lane. Twilio Programmable Voice, called directly from the box over outbound HTTPS (`POST /2010-04-01/Accounts/{sid}/Calls.json` with an inline `Twiml` parameter, `<Say voice="woman">`). The spoken text comes from a fixed enum-only template. No ElevenLabs, no Teams, no ACS.**

This is Option 2's telephony layer with ElevenLabs removed, and here is why. The repo's ElevenLabs lane (`jarvis-voice/jarvis_voice/tts_elevenlabs.py`) does not place calls. It streams `POST {base}/v1/text-to-speech/{voice}/stream` into the local `AudioOut`, the laptop speakers. Making ElevenLabs call a phone needs its Agents outbound-call API, and that API needs a Twilio number imported with Twilio credentials and runs an LLM agent on the call [6][7]. So Twilio is required either way. ElevenLabs adds a second processor, an LLM brain (Kenneth rejected that architecture in June), and about $0.08/min, and it adds no capability an urgent alert needs.

Option 1 loses on time and plumbing:
- ACS PSTN is off the table. Microsoft announced ACS retirement on 2026-09-23, effective 2028-09-30. Customers without an ACS resource created before **2026-10-23** cannot acquire PSTN numbers [3].
- Teams VoIP calling would work, but only after four things exist. Kenneth needs a tenant he owns. He needs a single-tenant bot with tenant-wide `Calls.Initiate.All` admin consent. He needs a public HTTPS calling webhook (Funnel). And he needs a publicly hosted WAV for `playPrompt`, because Graph has no TTS [1][2][4][5]. That puts it behind the same three blockers already holding the Teams front door.

The push fallback (Pushover emergency priority with iOS Critical Alerts) does **not** satisfy "JARVIS able to call him". It isn't a call, and it needs data plus the app. It is better than a call at one thing: it repeats until he acknowledges [10][11]. Don't build it now. Section 4 names it as the fallback to add only if the call lane fails its live test.

## How it works

### Option 1a: Teams bot calling a Teams user (VoIP)
- **Shape.** `POST /communications/calls` with `serviceHostedMediaConfig` targets a Teams user by AAD object id. After `established`, `POST /communications/calls/{id}/playPrompt` plays a `mediaInfo.uri` audio file [1][2]. `playPrompt` only works on service-hosted media calls, and it takes a URI, not text [2]. So JARVIS would render the WAV locally (Piper) and serve it at a public URL.
- **Windows Server / public IP: not needed for this shape.** That requirement belongs to application-hosted media, meaning raw audio frames. The rule there: "Production application-hosted media bots must be deployed on a Windows Server guest Operating System (OS) in Azure," with an instance-level public IP per VM, C#/.NET only, no Azure web app [4]. ElevenLabs' own Teams media-bot guide confirms it independently (Windows Server VM, 2+ cores, public IP, CA-issued cert) [9]. A play-a-prompt alert can use service-hosted media and skip all of that.
- **What it still needs.**
  - A bot registration with calling enabled on the Teams channel, plus "Webhook (for calling)" set to "your HTTPS URL where you receive incoming notifications" [5]. On this box that means a second Funnel route.
  - Application permission `Calls.Initiate.All`, which needs admin consent. Delegated isn't supported [1][5].
  - Single-tenant only for new bots: "multi-tenant bot creation will be deprecated after July 31, 2025" [12].
  - A tenant Kenneth owns, because `teams_channel.py:113` refuses SHU's tenant `51f07c22-...`, correctly.
- **Teams to PSTN (calling his phone number from the bot)** is much heavier. It needs an application instance (resource account), a virtual-user license plus a calling plan, and a tenant-admin number assignment [13]. Exact license cost was not verified. A Teams admin page says Calling Plan licenses on resource accounts stopped being supported for on-behalf-of PSTN outbound on 2025-11-01, and pay-as-you-go or communications credits are required instead. Whether that page covers Graph bots is (unverified).
- **Cost.**
  - Azure Bot Service: Teams is a standard channel with unlimited messages [14].
  - The tenant: M365 Business Basic, reported at $7/user/month on annual terms after a 2026-07-01 increase. That figure comes from (secondary sources only; Microsoft's page timed out). Call it **about $7/mo** plus Kenneth's time.
- **Time to ship:** weeks. The Teams front door is blocked on the tenant, on the remote capability floor (P1-1), and on ultron's Funnel gate (`os/forge/command-channel/PLAN.md` blockers 1-3). Calling adds a second public webhook and a Graph-notification validator on top.

### Option 1b: ACS Call Automation to PSTN
- Technically it fits well. Create Call reaches phone numbers, Play supports TTS and SSML, and mid-call events arrive on "the web hook callback URI specified when you ... place a new outbound call", so it needs a public HTTPS endpoint [15].
- **It is closing.** Quotes from the guide [3]:
  - "On September 23, 2026, Microsoft announced the retirement of Azure Communication Services (ACS) as a standalone offering, effective September 30, 2028."
  - "Restrictions on retiring services will begin with limiting onboarding for customers without an Azure Communication Services resource created before October 23, 2026. These customers will not be able to acquire phone numbers for retiring telephony workloads, including PSTN calling and SMS."
  - Call Automation becomes a breaking change, restricted to Teams interop scenarios (Teams Phone Extensibility) [3][15].
- So the only way to keep it alive is to create an ACS resource in the next 2 days and then migrate off it before 2028. Don't.

### Option 2: the repo's ElevenLabs lane (static read; no entry point executed)
- **What the code does.** `ElevenLabsTTS._open_stream()` sends `text` + `model_id` to `/v1/text-to-speech/{voice_id}/stream?output_format=pcm_24000` and pipes the PCM to `AudioOut.play_stream`. No module in `jarvis_voice/` places a phone call. A grep across the package for `calls\.create|Calls\.json|outbound.call|place_call|<Say|twiml` only hits `sms_channel.py` (its empty-TwiML webhook ack at lines 28, 63-65 and 272). The only telephony code is `sms_channel.py`, which does Twilio SMS over stdlib REST.
- **Deployed state** (read today from `jarvis-voice/config.yaml` and `.env`):
  - `tts.backend: "piper"`
  - `elevenlabs_voice_id: ""`
  - `ELEVENLABS_API_KEY` present, 64 chars, validity untested
  - `sms.enabled: false`
  - no `TWILIO_*` keys in `.env`
  - The lane is off and would fall back to Piper anyway.
- **What "making it call" means at ElevenLabs.** `POST https://api.elevenlabs.io/v1/convai/twilio/outbound-call` requires `agent_id`, `agent_phone_number_id`, `to_number`. The run is an agent with `llm`/`prompt` overrides; `first_message` is the closest thing to a fixed line [6]. The number has to be a Twilio number linked by entering a Twilio SID and token (or an API key) into ElevenLabs [7].
- **Cost.** Agents are $0.08/min, plus LLM usage on realtime models [8]. Twilio's number and minutes come on top.
- **The other ElevenLabs path:** render the audio at ElevenLabs, then have Twilio `<Play>` it. That needs a public URL for the file and sends the text to ElevenLabs and the audio to Twilio: two processors, purely for voice quality.

### Recommended lane mechanics (Twilio direct)
- **Place.**
  - Endpoint: `POST Calls.json` with `To`, `From`, `Twiml`, `Timeout=25`, `MachineDetection=Enable`.
  - When `Twiml` is supplied, Twilio does not fetch from `Url`, and `StatusCallback` is optional [16]. **So the lane needs no inbound endpoint at all.**
  - Inline TwiML is capped at 4,000 chars. `Timeout` defaults to 60s, max 600 [16].
- **Confirm without a webhook.** Poll `GET Calls/{Sid}.json`:
  - `status` is one of queued, ringing, in-progress, canceled, completed, failed, busy, no-answer.
  - `AnsweredBy` is human or machine when AMD is on.
  - `Duration` is empty for busy, failed or unanswered calls [16].
  - Delivered means `completed` + `human`. Anything else counts as a miss.
- **Retry into iOS's breakthrough rule.** Focus can "allow repeated calls (two or more calls from the same person within 3 minutes)" [17], so retry at 120s. Better still, save the number as a contact and turn on **Emergency Bypass** on its ringtone, which lets sounds through "even when your iPhone or notifications are silenced" [17]. A saved contact also gets past Silence Unknown Callers, which still alerts for "people in your contacts" [18].
- **Voice.** Use `<Say voice="woman">`. Twilio Basic voices are free and synthesized by Twilio. Polly and Google voices would add Amazon or Google as subprocessors [19].
- **Price.** $1.15/mo per local number, $0.0140/min outbound US, Basic TTS free, AMD $0.0075/call [20]. Billing increment isn't stated on the page; this brief assumes whole minutes.
- **Hardening Twilio offers.**
  - Restricted API Keys have been GA since 2025-12-10 (US region; Voice supported), so the box can hold a key that can only create and read Calls [21].
  - Geo Permissions should be US only [22].
  - Trial accounts call only verified numbers, max 5 [23]. The trial-only "press any key" preamble [23b] means he must upgrade before go-live.

## How this applies to Kenneth's stack

**What ships fastest on this box.** Twilio direct, by a wide margin:
- It is outbound HTTPS only, so it doesn't touch Funnel, Tailscale ACLs or the Teams blockers.
- `sms_channel.py` already holds the stdlib Twilio REST pattern (basic auth + form encoding) to copy.
- Build size: one ~150-line module plus a renderer and tests, staged in `os/forge/` and applied to `jarvis-voice/` by its owner. jarvis-voice belongs to no OS; the same staging rule as `os/forge/teams-front-door/DESIGN.md:121` applies.

**Build shape (for stark; staged, ultron-gated):**
1. `call_channel.py` with `place_urgent_call(incident)`, and config `call:` keys: `enabled: false`, `from_number`, `to_number` (a single number, with a code-level refusal of any other `To`), `max_attempts: 3`, `retry_gap_s: 120`, `ring_timeout_s: 25`, `daily_cap: 5`, and a kill-switch env var.
2. **Renderer is enum-only.** `render(severity: P0|P1, os: TORQUE|PRISM|OUTCRY|ANVIL|BALLAST, rule_id: ^[A-Z]{1,3}-[0-9]{1,2}$)`, then a final whole-string allowlist regex `^[A-Za-z0-9 .,-]{1,200}$`. Example output: "Urgent. Priority zero. ANVIL, rule P-3. Open the cockpit." Use OS **codenames**, never ids, because the id `auctus` is a business name. No f-string ever takes agent text. Property-test it with an attack alphabet (`< > & " ' newline` plus non-ASCII) per les-00019. Run the test through the exported `render()`, not a mirror (les-00023).
3. **Only caller is the urgent-ping policy evaluator** (Phase A item 4) through the bus `escalate` patch. Agents can request an escalation; they cannot write words into it.
4. **Every attempt goes to the actions ledger:** incident id, attempt n, status, answered_by. The template is the only content, so the ledger carries nothing new.
5. **A missed call (3 attempts, no human) is itself an event.** Write it to the local outbox and cockpit, so silence never reads as "delivered".

**Setup Kenneth must do himself (about 30 min):**
- Create a Twilio account and verify his mobile.
- Upgrade and load a small prepaid balance with **auto-recharge off**. The minimum top-up is unverified.
- Buy one US local number ($1.15/mo).
- Create a **Restricted** API key: Calls create + read only.
- Set Voice Geo Permissions to US only.
- Put `TWILIO_ACCOUNT_SID`, `TWILIO_API_KEY_SID` and `TWILIO_API_KEY_SECRET` in `jarvis-voice/.env`. Check the trailing newline: the 07-05 `.env` glue bug was exactly this.
- Save the number as the contact "JARVIS URGENT" and turn on Emergency Bypass on its ringtone.
- Approve one live test call, with the phone in Focus and on silent.

**Monthly cost:** $1.15 for the number, plus about $0.0215 per attempt (1 min + AMD). Ten incidents a month at up to 3 attempts each comes to **about $1.80/mo**. Teams would be about $7/mo before any engineering. ElevenLabs-agent calling would be Twilio's cost plus at least $0.08/min.

**Security surface:**
- *New listening surface: none.* This is the deciding difference from SMS (inbound webhook) and from Teams calling (inbound calling webhook on Funnel).
- *Credential:* a restricted key that can only create and read Calls. The worst case on leak is toll fraud to US numbers, capped by the prepaid balance with no auto-recharge, US-only geo permissions, and a key that can't buy numbers or read messages [21][22].
- *Content leaving Anthropic:* the spoken text goes to Twilio, and if it reaches voicemail, also to Apple's voicemail transcription. **Allowed: Class C template output only**, meaning severity, OS codename, rule id and a fixed "open the cockpit" instruction. **Forbidden without a ruling:**
  - person, client or prospect names
  - company names
  - amounts
  - email subjects or calendar titles
  - any LLM- or agent-generated text
  - tickers and levels (public Class B, but keep v1 template-only; add later with a named reason under the 08-23 per-payload rule)
- *Why the egress guard isn't the control here:* `egress_guard.scan()` blocks the identity term "jarvis" non-allowlistably (memory: voice-lane egress finding, 2026-09-01). A speech-shaped payload needs a closed template, not a scanner.
- *Metadata that is Class A by the letter of CLAUDE.md section 8:* Kenneth's own phone number and call timestamps at Twilio. Any phone call on any lane has this unavoidably; Teams would put the same at Microsoft. It needs **one explicit ruling** before go-live. It is cheap and reversible, so it belongs in `/decide`, not `/board`.

**Failure modes:**
- **Box asleep or offline: no call.** This is the most important one, because the lane is silent exactly when the box dies, and none of the three options fixes it. A box-down alarm needs an off-box dead-man switch; see "push further".
- Carrier spam labelling of a new number (unverified; settle with the live test).
- Twilio balance exhausted: a 4xx on create. Log it, outbox it, never retry-storm.
- AMD wrongly calling Kenneth a machine. Retry handles it, at worst one extra call. AMD may also add a few seconds of silence before speech (unverified).
- Call storms from a looping escalation: `daily_cap`, incident dedupe and the kill switch.
- The trial preamble, if he doesn't upgrade.

## How this connects to the wiki
- Strengthens: `[[project-jarvis-voice-channels]]`. Confirms from code that the ElevenLabs lane is "mouth only" (local speakers) and has no telephony. Kenneth's June rejection of ElevenLabs-as-brain also rules out its Agents calling product.
- Strengthens: `[[project_voice_lane_egress_guard_reach]]`. This is another speech-shaped payload where a scanner is the wrong control. A closed template is the control.
- Contradicts: `os/forge/command-channel/PLAN.md` row "Voice-call lane evaluation (Teams/ACS vs the ElevenLabs lane)". The binary framing is wrong: ACS is closing, and ElevenLabs can't call without Twilio.
- New page worth writing: `[[acs-retirement-2028]]`. ACS standalone retires 2028-09-30 and new-customer PSTN numbers close 2026-10-23. Any future Auctus client deliverable that proposes ACS SMS, email or PSTN is building on a retiring product.
- New page worth writing: `[[closed-template-egress]]`. The pattern: when a third-party egress payload is speech or short alerts, enforce a typed enum renderer with a whole-string allowlist instead of a content scanner.

## Where we're uncertain
- ACS onboarding cutoff (2026-10-23): one primary source, read today. Microsoft says further restrictions may come "at any time after October 23, 2026" [3].
- Whether the Twilio trial preamble really disappears on upgraded accounts: Twilio's trial doc says trial-only, while one community thread reports it on a paid account (unverified). The live test settles it.
- Billing increment (per-minute rounding) and the minimum prepaid top-up on upgrade: not on the pages read.
- Teams PSTN licensing for bots after the 2025-11-01 resource-account change, and whether Teams VoIP calls on iOS respect Focus or Emergency Bypass the way PSTN calls do: (unverified). Moot unless Option 1 is reopened.
- M365 Business Basic $7 price: secondary sources only.
- `ELEVENLABS_API_KEY` is 64 chars. Current ElevenLabs keys are typically shorter (`sk_` prefix) (inference), so the value may be stale or glued. Irrelevant to this lane, but it's worth one check if Kenneth ever turns the TTS backend on.
- Nothing here was executed against a live API. Every Twilio and Microsoft behavior above is from docs, read 2026-10-21.

## If Kenneth wants to push further
- **Off-box dead-man switch.** A box that dies can't call him. The cheapest honest fix is an external heartbeat monitor that alerts when the box stops checking in. It needs its own ultron pass and a check on what the heartbeat payload reveals.
- **Pushover as a second channel, only if the live call test fails.** It costs $4.99 once [24]. Emergency priority repeats every 30s or more until acknowledged, for up to 3h [10], and Critical Alerts bypass the mute switch and DND once enabled in-app [11]. It is a push notification, not a call.

## Sources

Accessed 2026-10-21. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Microsoft Graph: Create call (v1.0).** https://learn.microsoft.com/en-us/graph/api/application-post-calls?view=graph-rest-1.0 - application-only perms; service-hosted media example to a Teams user; PSTN scenarios. Tier: primary.
2. **Microsoft Graph: call playPrompt.** https://learn.microsoft.com/en-us/graph/api/call-playprompt?view=graph-rest-1.0 - service-hosted only; prompt is a media URI. Tier: primary.
3. **ACS retirement and breaking changes guide** (updated 2026-10-08). https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide - 2028-09-30 retirement; 2026-10-23 phone-number cutoff; Call Automation breaking change. Tier: primary.
4. **Teams: application-hosted media bot requirements.** https://learn.microsoft.com/en-us/microsoftteams/platform/bots/calls-and-meetings/requirements-considerations-application-hosted-media-bots - Windows Server in Azure, ILPIP, C#. Tier: primary.
5. **Teams: register calls and meetings bot** (2026-06-10). https://learn.microsoft.com/en-us/microsoftteams/platform/bots/calls-and-meetings/registering-calling-bot - calling webhook HTTPS; admin consent. Tier: primary.
6. **ElevenLabs API: Twilio outbound call.** https://elevenlabs.io/docs/api-reference/twilio/outbound-call - agent_id, agent_phone_number_id, to_number; LLM overrides. Tier: primary.
7. **ElevenLabs: Twilio native integration.** https://elevenlabs.io/docs/eleven-agents/phone-numbers/twilio-integration/native-integration - Twilio SID + token entered into ElevenLabs. Tier: primary.
8. **ElevenLabs API pricing.** https://elevenlabs.io/pricing/api - Agents $0.08/min (+LLM on realtime); Starter $6, Creator $22. Tier: primary.
9. **ElevenLabs: Teams Graph media bot.** https://elevenlabs.io/docs/eleven-agents/phone-numbers/microsoft-teams/graph-media-bot - independent confirmation of Windows VM / public IP / CA cert for app-hosted media. Tier: primary (vendor doc).
10. **Pushover API: priority.** https://pushover.net/api#priority - emergency retry >=30s, expire <=10800s, ack cancels. Tier: primary.
11. **Pushover blog: iOS Critical Alerts** (2020-02). https://blog.pushover.net/posts/2020/2/ios-critical-alerts - bypass mute switch and DND; off by default. Tier: primary (vendor), dated.
12. **Azure Bot quickstart** (multi-tenant deprecation after 2025-07-31). https://learn.microsoft.com/azure/bot-service/abs-quickstart - via search summary; page not fetched directly. Tier: primary (read via search).
13. **Graph: manage phone numbers for bots.** https://learn.microsoft.com/en-us/graph/cloud-communications-phone-number - application instance + virtual user license + calling plan. Tier: primary.
14. **Azure Bot Service pricing.** https://azure.microsoft.com/en-us/pricing/details/bot-services/ - Teams = standard channel, unlimited. Tier: primary.
15. **ACS Call Automation overview** (updated 2026-09-23). https://learn.microsoft.com/en-us/azure/communication-services/concepts/call-automation/call-automation - Create Call to PSTN, Play TTS, webhook callbacks, retirement banner. Tier: primary.
16. **Twilio: Call resource.** https://www.twilio.com/docs/voice/api/call-resource - Twiml param (4,000 chars, no Url fetch), Timeout, MachineDetection, status/AnsweredBy/Duration. Tier: primary.
17. **Apple: Allow or silence notifications for a Focus on iPhone.** https://support.apple.com/guide/iphone/allow-or-silence-notifications-for-a-focus-iph21d43af5b/ios - repeated calls within 3 minutes; Emergency Bypass. Tier: primary.
18. **Apple: Block or avoid unwanted calls on iPhone.** https://support.apple.com/en-bw/guide/iphone/iphe4b3f7823/ios - Silence Unknown Callers still alerts for contacts. Tier: primary (via search summary).
19. **Twilio TwiML <Say>.** https://www.twilio.com/docs/voice/twiml/say - Basic voices free; Polly/Google synthesized by those vendors. Tier: primary.
20. **Twilio Voice pricing, US.** https://www.twilio.com/en-us/voice/pricing/us - $0.0140/min outbound, $1.15 local number, AMD $0.0075/call, TTS tiers. Tier: primary.
21. **Twilio changelog: Restricted API Keys GA** (2025-12-10). https://www.twilio.com/en-us/changelog/restricted-api-keys-ga - per-key permissions; US region; Voice supported. Tier: primary.
22. **Twilio: Voice dialing geographic permissions.** https://www.twilio.com/docs/voice/tutorials/voice-dialing-geographic-permissions - restrict countries against toll fraud. Tier: primary (via search summary).
23. **Twilio: trial accounts.** https://www.twilio.com/docs/usage/trials - verified recipients only, max 5, 30-day expiry. Tier: primary. 23b: the trial "press any key" preamble is attributed to Twilio's trial docs in search results, but the fetched page didn't show the sentence. Tier: primary (partially verified).
24. **Pushover pricing.** https://pushover.net/pricing - $4.99 USD one-time per platform. Tier: primary.

Repo sources (read 2026-10-21, static only, no entry point executed): `jarvis-voice/jarvis_voice/tts_elevenlabs.py` (`_open_stream`, `say_with_barge_in`), `jarvis-voice/jarvis_voice/sms_channel.py` (Twilio REST pattern), `jarvis-voice/jarvis_voice/egress_guard.py`, `jarvis-voice/config.yaml` (tts / sms blocks), `jarvis-voice/.env` (key names and lengths only), `os/forge/teams-front-door/src/teams_channel.py:110-113,180-200`, `os/forge/command-channel/PLAN.md`, `inbox/routed/2026-10-21-command-channel-v1.md`, `decisions/2026-08-23-class-a-third-party-egress.md`.

### Triangulation notes
- **App-hosted media needs Windows Server + public IP**: [4] and [9] agree. [1] and [2] show the service-hosted path that avoids it.
- **ACS PSTN is closing**: [3] states the dates. [15] carries the same retirement banner on the Call Automation page. Both are Microsoft, so this isn't independent of the vendor, but it is the vendor's own commitment.
- **ElevenLabs calling requires Twilio**: [6] needs an `agent_phone_number_id`, and [7] shows that id comes from a Twilio number linked with Twilio credentials. The repo code (no telephony in `tts_elevenlabs.py`) agrees.
- **Twilio needs no inbound endpoint when `Twiml` is inline**: [16] states it directly. Status polling fields in [16] cover confirmation. Single vendor source, but it is the API reference.
- **iOS breakthrough**: [17] covers Emergency Bypass and repeated calls, and [18] covers Silence Unknown Callers. Both are Apple.

Save to: os/forge/research/2026-10-21-voice-call-lane.md - written directly by Vision (forge research dir, not the wiki).
