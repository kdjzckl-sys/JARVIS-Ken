# 2026-11-20 SHU inboxes (3 manual sends)

Drafted by extro on Kenneth's word in the OUTCRY seat ("yes just draft them"). Nothing sent.

**SHU Outlook Drafts owns these now** (Kenneth, 2026-11-20: "draft the emails"). OUTCRY loaded all three into the Drafts folder of kenneth.lionel@student.shu.edu through desktop Outlook COM at 23:30 ET. They end "Best, / Kenneth Lionel". Recipients were re-added and resolved, then synced, and the M365 read-back shows each server draft with its address. Open Drafts and press Send yourself. `SEND.html` is retired (`SEND.RETIRED-2026-11-20.html`) so no email has two owners.

| id | to | subject |
|---|---|---|
| thrive-capital-summer-fellows | summer_fellows@thrivecap.com | Thrive Summer Fellowship 2027 question |
| new-york-life-talent-acquisition | talentacquisition@newyorklife.com | Question on 2027 Strategy & Ops internship |
| bryan-li | lib@berkeley.edu | Berkeley Trading Competition 2027 question |

Deadlines: Thrive 2026-12-11, NYL 2026-12-31, Berkeley Trading Competition 2026-12-06 (11:59 PM PST).

After you send, log it:

```
py -3 bin/network/mark_sent.py thrive-capital-summer-fellows new-york-life-talent-acquisition bryan-li --mailbox outlook
```

(Log only the ids you actually sent.) Bryan Li is a manual send because network student-org is not S&T and the auto-sender only carries s-and-t.
