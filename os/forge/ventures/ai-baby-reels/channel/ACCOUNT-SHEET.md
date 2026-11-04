# Nap Time Network: account sheet (paste-only)

Do all four on your phone, in this order: YouTube, Instagram, Facebook, TikTok (about 25 min total). Use 2FA on each. Agents cannot create accounts.
Assets (send to your phone via AirDrop/Drive/email): `channel/assets/avatar.jpg` (800x800), `youtube-banner-2560x1440.jpg`, `facebook-cover-1640x624.jpg`.

**Display name everywhere:** `Nap Time Network`
**Handle:** `naptimenetwork`. Fallbacks in order: `naptimenetworktv`, `thenaptimenetwork`.
**Handle check (plain GET, UNVERIFIED; signup is the real check):** YouTube `@naptimenetwork` returned 200 (likely TAKEN or a placeholder page); `@naptimenetworktv`, `@thenaptimenetwork`, `@naptimenet` returned 404 (look FREE). Instagram, TikTok and Facebook return 200 for any name (login wall), so the GET says nothing; try the name at signup. YouTube handles are separate from the channel name, so a different handle there is fine. Keep the display name identical.
**Link in bios:** none yet. After YouTube exists, put `youtube.com/@<your final handle>` in the IG, TikTok and FB link fields.

## 1. YouTube (Google account)
1. YouTube app, profile icon, Your channel, Create channel (or youtube.com, avatar, Create a channel).
2. Name: `Nap Time Network`. Handle: `@naptimenetwork` (else fallback). Upload `avatar.jpg`. Create.
3. Customize channel (desktop/studio.youtube.com is easier for these): Branding tab, upload `youtube-banner-2560x1440.jpg`. Text sits inside the 1546x423 safe area.
4. Basic info: paste description from `youtube-pack.md` (limit 1000), paste keywords (limit 500), country United States, links: none yet.
5. Settings, Channel, Advanced settings: **Audience: "No, set this channel as not made for kids."** (STRATEGY compliance: made for kids NO.)
6. Settings, Upload defaults: category `Entertainment`; visibility Public; **Altered content: Yes (synthetic/altered)**; **made for kids: No**; description template from `youtube-pack.md`; tags: paste keywords; comments On (hold potentially inappropriate for review).
7. Enable 2-step verification, and verify phone (needed for >15 min uploads and API access later).
8. Create 3 playlists (copy from `youtube-pack.md`).
9. Hand back: say "YT done" plus the final handle. Next is a Google Cloud project + OAuth consent for the uploader (separate step).

## 2. Instagram (Add account, Professional)
1. Instagram app, profile, menu, Settings, Add account, **Create new account**. Email `astanwa+naptime@gmail.com`, username `naptimenetwork`, name `Nap Time Network`, set a password (save it in your password manager).
2. Profile photo: `avatar.jpg`.
3. Settings, Account type and tools, **Switch to professional account**, **Creator**. Category: **Digital Creator** (alt: Entertainment).
4. Edit profile: Bio (150 max, 91 used):
```
AI comedy by babies, for adults.
New episodes daily.
AI-generated. Characters are fictional.
```
5. Link: leave blank until YouTube exists, then add the channel URL.
6. If "AI label" / "AI info" appears in Settings, leave it ON for every post.
7. Turn on 2FA (Accounts Center, Password and security).
8. Meta app consent (Instagram Login API) comes later; the account must be Professional first. Hand back: "IG done".

## 3. Facebook Page
1. Facebook app, menu, Pages, Create (from your personal profile; no personal posting happens).
2. Page name `Nap Time Network`. Category: **Entertainment Website** (alt: Comedian, Media/News Company). Pick the first offered.
3. Intro (101 max, 87 used): `AI comedy by babies, for adults. Fictional characters, AI-generated. New episodes daily.`
4. Profile photo `avatar.jpg`; cover `facebook-cover-1640x624.jpg`.
5. Page settings, Page setup: username `naptimenetwork` (else fallback). Website: blank until YouTube exists.
6. Do not mark the Page as for children. Add a second admin only if you want a recovery path.
7. Hand back: "FB done".

## 4. TikTok (in-app signup)
1. TikTok app, Profile, Sign up, **Use email**, `astanwa+naptime@gmail.com`, set password, your real birthday (adult).
2. Username `naptimenetwork`; name `Nap Time Network`. Profile photo `avatar.jpg`.
3. Bio (80 max, 65 used): `AI comedy by babies, for adults. New episodes daily. #AIgenerated`
4. Personal/Creator is fine for manual posting. Category (if asked): Entertainment.
5. Settings, Privacy: Private account OFF; Allow downloads ON.
6. **Every post:** More options, **AI-generated content: ON**; never set as for kids; caption includes `#AIgenerated`.
7. Link in bio needs 1,000 followers or a Business account; skip for now. Turn on 2FA. Hand back: "TT done".

## Day-0 checklist
- YT: not made for kids; altered/synthetic = Yes; upload default Entertainment.
- IG: Professional/Creator; AI info on.
- FB: Page category Entertainment; `is_ai_generated` is set by the poster.
- TT: AIGC label ON; first posts by hand (manifest `manual_due`).
- Every caption: first line "AI-generated comedy. Characters are fictional." and `#AIgenerated`.
- Never use kids, nursery or baby song in any bio or caption.
