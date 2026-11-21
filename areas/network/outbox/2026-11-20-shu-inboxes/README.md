# 2026-11-20 SHU inboxes (3 manual sends)

Drafted by extro on Kenneth's word in the OUTCRY seat ("yes just draft them"). Nothing sent. Open `SEND.html`, press Send in SHU Outlook (kenneth.lionel@student.shu.edu) yourself.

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
