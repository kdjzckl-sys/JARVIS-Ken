#!/usr/bin/env python3
"""
Build the client delivery package.

  deliverable/DuBois-Posting-Packet.pdf   the guide: every post, its picture,
                                          its caption, and how to post it
  deliverable/Images/*.png                the pictures, named by post and date
  deliverable/Captions/*.txt              the words, one file per post per platform

Captions live here and nowhere else. The .txt files and the PDF are both
generated from this data, so they cannot drift apart.

Usage: python packet.py
"""

import base64
import datetime
import glob
import html
import os
import shutil
import subprocess
import tempfile
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
DELIV = os.path.join(HERE, "deliverable")
IMGDIR = os.path.join(DELIV, "Images")
CAPDIR = os.path.join(DELIV, "Captions")

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

EB_URL = "https://www.eventbrite.com/e/1999852412400"
EB_SHORT = "eventbrite.com/e/1999852412400"
EMAIL = "celebratingmaya@gmail.com"

# The five closing lines. Identical on every post -- that repetition is how a
# date sticks. Only the registration line changes, because Instagram will not
# make a link in a caption clickable and the other two will.
CLOSE_HEAD = """Stories That Change the World
W.E.B. Du Bois: Rebel with a Cause
Friday, October 9 · 2–5 p.m. · Doors 1:30
CALS Ron Robinson Theater · Little Rock"""

CLOSE = {
    "Instagram": CLOSE_HEAD + "\nFree. Registration link in our bio."
                              f"\nQuestions: {EMAIL}",
    "Facebook":  CLOSE_HEAD + f"\nFree. Reserve a seat: {EB_URL}"
                              f"\nQuestions: {EMAIL}",
    "LinkedIn":  CLOSE_HEAD + f"\nFree. Reserve a seat: {EB_URL}"
                              f"\nQuestions: {EMAIL}",
}

P1_SOCIAL = """A film that premiered on PBS American Masters this year is coming to Little Rock. One screening. Free.

W.E.B. Du Bois: Rebel with a Cause — narrated by Viola Davis, with performances by Common, Courtney B. Vance and Jeffrey Wright — tells the story of a man born five years after the Emancipation Proclamation who died in Ghana on the eve of the 1963 March on Washington. Nearly a century of American life, spent refusing the terms he was handed.

Then the room stays full. Producer and director Rita Coburn, who won a Peabody for Maya Angelou: And Still I Rise, sits down with Netflix vice president and former NFL player Wade Davis for the conversation afterward."""

P1_TAIL = """Presented by Celebrate! Maya Project with CALS and Netflix.

#WEBDuBois #CelebrateMayaProject #LittleRock #Arkansas #AmericanMasters #RitaCoburn #WadeDavis #BlackHistory #DocumentaryFilm"""

P1_LINKEDIN = """On Friday, October 9, Celebrate! Maya Project brings W.E.B. Du Bois: Rebel with a Cause to the CALS Ron Robinson Theater in Little Rock — a PBS American Masters documentary, screening free and open to the public.

The film is directed and produced by Rita Coburn, a Peabody and Emmy winner whose body of work — Maya Angelou, Marian Anderson, and now Du Bois — amounts to a deliberate project: keeping Black American lives in the historical record, told at full length. She will be joined in conversation by Wade Davis, a Netflix vice president and former NFL player."""

P1_LI_TAIL = "Presented with CALS and Netflix, as part of Stories That Change the World."

P2_SOCIAL = """"Either the United States will destroy ignorance, or ignorance will destroy the United States."

Du Bois said that in 1905. Two people are coming to Little Rock to sit with it.

Rita Coburn started as a production assistant at a Chicago television station in 1980. Four decades later she has a Peabody and an Emmy, and a filmography — Maya Angelou, Marian Anderson, W.E.B. Du Bois — that reads as one long argument for putting Black American lives on the record at full length. She directed and produced this film.

Wade Davis was born in Jacksonville, Arkansas, grew up mostly in Denver, and still says his Southern roots live in soul food, gospel and the blues. He played professional football, became the NFL's first LGBT inclusion consultant, served as a national surrogate for President Obama, taught at NYU, and is now a vice president at Netflix.

Coburn has spent years on the question of what this country owes the people inside it. Davis asks a narrower, harder version of it of the organizations he advises. That is the conversation, and it starts the moment the film ends."""

# Rita's headshot is a credited press photo. Now that slide 1 actually publishes
# it, the credit ships inside the caption rather than living in a note somewhere
# -- a credit the poster has to remember is a credit that gets dropped.
P2_CREDIT = "Photo of Rita Coburn by Megan Schmidt."

P2_TAIL = "#RitaCoburn #WadeDavis #WEBDuBois #Netflix #CelebrateMayaProject #LittleRock #Arkansas #Leadership"

P2_LINKEDIN = """Rita Coburn and Wade Davis have worked inside institutions that do not usually talk to each other — public broadcasting, an NFL locker room, a presidential campaign, a streaming company — and both have spent their careers on the same subject: what has to be true inside an institution before the people in it can do their best work.

Du Bois asked what a democracy owes the people inside it. That question is 120 years old and has not aged.

On Friday, October 9, Coburn screens W.E.B. Du Bois: Rebel with a Cause at the CALS Ron Robinson Theater in Little Rock and stays for a conversation with Davis, a Netflix vice president who was born in this state."""

P2_LI_TAIL = "Presented by Celebrate! Maya Project with CALS and Netflix."

P3_SOCIAL = """In 1915, in The Crisis, W.E.B. Du Bois wrote that the idea a woman is weaker than a man was "sheer rot" — the same sort of thing, he said, that people say about 'darker races' and 'lower classes.'

Most people know the color line sentence. Fewer know that one.

He was born five years after the Emancipation Proclamation and died in Ghana on the eve of the 1963 March on Washington. In between: Fisk, then a Harvard doctorate in 1895 — the first ever awarded to a Black man by that institution — The Souls of Black Folk, the Niagara Movement, the NAACP, and sixty years of writing that has not stopped being current.

Swipe for three things he said. Then come see the film.

W.E.B. Du Bois: Rebel with a Cause — narrated by Viola Davis, with performances by Common, Courtney B. Vance and Jeffrey Wright."""

P3_TAIL = "#WEBDuBois #TheSoulsOfBlackFolk #BlackHistory #CelebrateMayaProject #LittleRock #Arkansas #AmericanMasters #TheCrisis"

P4_SOCIAL = """The first Black man to receive a doctorate from Harvard. Screening for free, in a public library theater, in the state capital.

A film like this does not arrive in Arkansas on its own. Somebody decides it should.

CALS — the Central Arkansas Library System — is giving us the Ron Robinson Theater. A library co-hosting a Du Bois film is not a coincidence. He would have understood the assignment.

Netflix is bringing the film to a public audience here, and sending vice president Wade Davis to sit in the conversation afterward rather than lend a name to it.

Our president, Janis F. Kearney, put it plainly: this screening happens in Little Rock because CALS and Netflix decided Arkansas should have it."""

P4_TAIL = "#CALS #Netflix #PublicLibraries #WEBDuBois #CelebrateMayaProject #LittleRock #Arkansas"

P4_LINKEDIN = """Three organizations are putting W.E.B. Du Bois: Rebel with a Cause in front of a Little Rock audience on October 9, free of charge.

CALS is providing the Ron Robinson Theater — the civic infrastructure that makes a public screening possible at all.

Netflix is bringing the film to this audience and sending vice president Wade Davis into the post-screening conversation.

Celebrate! Maya Project is convening it, as part of Stories That Change the World — our ongoing work making storytelling central to how we educate young people and adults across this state.

Partnerships get announced constantly and mean very little. This one produced a specific outcome: a documentary about the first Black man to earn a Harvard doctorate, screening for free, in a public library theater, in the state capital."""

P5_SOCIAL = """Today. 2 p.m., CALS Ron Robinson Theater, Little Rock.

W.E.B. Du Bois: Rebel with a Cause — the PBS American Masters documentary — screens this afternoon, followed by a conversation between director Rita Coburn and Netflix vice president Wade Davis.

Doors at 1:30. Free. Walk-ins welcome while seats last."""

P5_TAIL = "#WEBDuBois #CelebrateMayaProject #LittleRock #Arkansas #AmericanMasters"


def body(*chunks):
    return "\n\n".join(c for c in chunks if c)


POSTS = [
    {
        "n": 1, "date": "Monday, September 14", "slug": "1 - Sept 14",
        "title": "The Announcement",
        "job": "Put the date in people's heads. Nothing else.",
        "images": ["post1-announcement.png"],
        "imgnames": ["1 - Sept 14 - Announcement.png"],
        "captions": {
            "Instagram": lambda: body(P1_SOCIAL, CLOSE["Instagram"], P1_TAIL),
            "Facebook":  lambda: body(P1_SOCIAL, CLOSE["Facebook"], P1_TAIL),
            "LinkedIn":  lambda: body(P1_LINKEDIN, CLOSE["LinkedIn"], P1_LI_TAIL),
        },
    },
    {
        "n": 2, "date": "Thursday, September 17", "slug": "2 - Sept 17",
        "title": "The Conversation",
        "job": "Sell the two people on stage — the reason to stay after the credits.",
        "images": ["post2-slide1-headshots.png", "post2-slide2-quote.png",
                   "post2-conversation.png"],
        "imgnames": ["2 - Sept 17 - Conversation - Slide 1 (Rita and Wade).png",
                     "2 - Sept 17 - Conversation - Slide 2 (quote).png",
                     "2 - Sept 17 - Conversation.png"],
        "note": "Slide 1 carries a credited press photo. The line "
                "<b>&ldquo;Photo of Rita Coburn by Megan Schmidt.&rdquo;</b> is already at the "
                "bottom of all three caption files &mdash; leave it in. On Instagram it may be "
                "moved into the first comment instead, but it has to appear somewhere.",
        "captions": {
            "Instagram": lambda: body(P2_SOCIAL, CLOSE["Instagram"], P2_CREDIT, P2_TAIL),
            "Facebook":  lambda: body(P2_SOCIAL, CLOSE["Facebook"], P2_CREDIT, P2_TAIL),
            "LinkedIn":  lambda: body(P2_LINKEDIN, CLOSE["LinkedIn"], P2_LI_TAIL, P2_CREDIT),
        },
    },
    {
        "n": 3, "date": "Tuesday, September 22", "slug": "3 - Sept 22",
        "title": "In His Own Words",
        "job": "Travel past your own followers. A quote card gets shared by people "
               "who have never heard of the event.",
        "images": ["post3-slide1-sheer-rot.png", "post3-slide2-color-line.png",
                   "post3-slide3-prosperity.png", "post3-slide4-key-art.png"],
        "imgnames": ["3 - Sept 22 - Slide 1.png", "3 - Sept 22 - Slide 2.png",
                     "3 - Sept 22 - Slide 3.png", "3 - Sept 22 - Slide 4.png"],
        "captions": {
            "Instagram": lambda: body(P3_SOCIAL, CLOSE["Instagram"], P3_TAIL),
            "Facebook":  lambda: body(P3_SOCIAL, CLOSE["Facebook"], P3_TAIL),
            "LinkedIn":  lambda: body(P3_SOCIAL, CLOSE["LinkedIn"], P3_TAIL),
        },
    },
    {
        "n": 4, "date": "Tuesday, September 29", "slug": "4 - Sept 29",
        "title": "Free, At the Library",
        "job": "Tell a Little Rock audience that a national film is coming to a room "
               "they can walk into for nothing.",
        "images": ["post4-free-library.png"],
        "imgnames": ["4 - Sept 29 - Free at the Library.png"],
        "captions": {
            "Instagram": lambda: body(P4_SOCIAL, CLOSE["Instagram"], P4_TAIL),
            "Facebook":  lambda: body(P4_SOCIAL, CLOSE["Facebook"], P4_TAIL),
            "LinkedIn":  lambda: body(P4_LINKEDIN, CLOSE["LinkedIn"], P4_TAIL),
        },
    },
    {
        "n": 5, "date": "Friday, October 9 · 8 a.m.", "slug": "5 - Oct 9",
        "title": "Day-of reminder",
        "job": "The last nudge, on the morning of.",
        "images": ["dayof-reminder.png"],
        "imgnames": ["5 - Oct 9 - Day-of reminder.png"],
        "captions": {
            "Instagram": lambda: body(P5_SOCIAL, CLOSE["Instagram"], P5_TAIL),
            "Facebook":  lambda: body(P5_SOCIAL, CLOSE["Facebook"], P5_TAIL),
            "LinkedIn":  lambda: body(P5_SOCIAL, CLOSE["LinkedIn"], P5_TAIL),
        },
    },
]

PLATFORMS = ["Instagram", "Facebook", "LinkedIn"]


def uri(path):
    with open(path, "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


CSS = """
@page{size:Letter;margin:0;}
*{box-sizing:border-box;margin:0;padding:0;}
body{
  background:#F7F2E8;color:#1E1B18;
  font-family:"Newsreader",Georgia,"Times New Roman",serif;
  font-size:13.5px;line-height:1.62;-webkit-print-color-adjust:exact;print-color-adjust:exact;
}
.page{
  width:8.5in;min-height:11in;padding:0.56in 0.72in 0.48in;
  page-break-after:always;position:relative;background:#F7F2E8;
}
.page:last-child{page-break-after:auto;}
h1,h2,h3,.cond{font-family:"Big Shoulders Display","Arial Narrow",sans-serif;}
.mono{font-family:"IBM Plex Mono",Consolas,monospace;}
.eyebrow{
  font-family:"IBM Plex Mono",Consolas,monospace;font-size:8.5px;font-weight:500;
  letter-spacing:.2em;text-transform:uppercase;color:#8A8072;
}
h1{font-size:56px;font-weight:800;line-height:.92;letter-spacing:-.005em;margin:10px 0 0;}
h1 em{font-style:normal;color:#B4292F;}
.lede{font-size:16px;line-height:1.55;color:#4A443C;max-width:5.9in;margin-top:16px;}
.rule{height:3px;background:#B4292F;margin:16px 0 0;}
.hair{height:1px;background:#D9CEB8;margin:20px 0;}

h2{font-size:30px;font-weight:700;line-height:1;letter-spacing:.005em;}
h3{font-size:19px;font-weight:700;line-height:1.05;margin-bottom:5px;}
p{margin-bottom:9px;}
p:last-child{margin-bottom:0;}
b,strong{font-weight:600;}
a{color:#1E1B18;}

.facts{display:flex;gap:0;border:1px solid #D9CEB8;margin-top:22px;background:#FCFAF4;}
.facts div{flex:1;padding:13px 15px;border-right:1px solid #D9CEB8;}
.facts div:last-child{border-right:0;}
.facts dt{font-family:"IBM Plex Mono",Consolas,monospace;font-size:8px;letter-spacing:.18em;
  text-transform:uppercase;color:#8A8072;margin-bottom:5px;}
.facts dd{font-size:14px;font-weight:600;line-height:1.25;}
.facts div:last-child{flex:1.5;}

.steps{counter-reset:s;margin-top:6px;}
.step{position:relative;padding-left:40px;margin-bottom:15px;counter-increment:s;}
.step::before{
  content:counter(s);position:absolute;left:0;top:1px;
  width:25px;height:25px;border-radius:50%;background:#1E1B18;color:#F7F2E8;
  font-family:"IBM Plex Mono",Consolas,monospace;font-size:12px;font-weight:600;
  display:flex;align-items:center;justify-content:center;
}
.step > b:first-child{display:block;font-size:15px;font-weight:600;margin-bottom:1px;}

.plat{border:1px solid #D9CEB8;background:#FCFAF4;padding:15px 17px;margin-bottom:13px;}
.plat h3{color:#B4292F;margin-bottom:7px;}
.plat .tag{font-family:"IBM Plex Mono",Consolas,monospace;font-size:8.5px;letter-spacing:.16em;
  text-transform:uppercase;color:#8A8072;float:right;font-weight:500;padding-top:5px;}

.note{border-left:3px solid #C9A227;background:#FBF6E6;padding:12px 15px;margin-top:16px;}
.note > b:first-child{font-family:"IBM Plex Mono",Consolas,monospace;font-size:9px;letter-spacing:.16em;
  text-transform:uppercase;color:#8A6A12;display:block;margin-bottom:4px;font-weight:600;}

.post-head{display:flex;align-items:flex-start;gap:16px;border-bottom:2px solid #1E1B18;
  padding-bottom:9px;margin-bottom:15px;}
.pnum{font-family:"Big Shoulders Display","Arial Narrow",sans-serif;font-size:62px;font-weight:800;
  line-height:.78;color:#B4292F;flex:none;}
.post-head .meta{flex:1;}
.post-head .when{text-align:right;flex:none;font-family:"IBM Plex Mono",Consolas,monospace;
  font-size:10px;line-height:1.5;color:#4A443C;}
.post-head .when b{display:block;font-size:13px;color:#1E1B18;font-weight:600;}
.job{font-size:13.5px;color:#4A443C;font-style:italic;margin-top:3px;}

.cols{display:flex;gap:22px;align-items:flex-start;}
.col-img{flex:none;width:2.75in;}
.col-img img{width:100%;display:block;border:1px solid #D9CEB8;}
.col-img .cap{font-family:"IBM Plex Mono",Consolas,monospace;font-size:8px;color:#8A8072;
  margin-top:6px;line-height:1.45;word-break:break-word;}
.col-txt{flex:1;min-width:0;}

.caption-box{border:1px solid #D9CEB8;background:#FCFAF4;padding:11px 13px;margin-bottom:9px;}
.cols + .caption-box{margin-top:0;}
.caption-box .hd{display:flex;justify-content:space-between;align-items:baseline;
  border-bottom:1px solid #E6DCC6;padding-bottom:5px;margin-bottom:7px;}
.caption-box .hd h3{margin:0;font-size:17px;}
.caption-box .hd span{font-family:"IBM Plex Mono",Consolas,monospace;font-size:8px;
  letter-spacing:.14em;text-transform:uppercase;color:#8A8072;}
.caption-body{font-size:10.4px;line-height:1.46;white-space:pre-wrap;}
.alt{margin-top:8px;padding-top:7px;border-top:1px dashed #DCD2BC;font-size:9.8px;
  line-height:1.45;color:#4A443C;}

.slides{display:flex;gap:9px;margin-bottom:14px;}
.slides figure{flex:1;}
.slides img{width:100%;display:block;border:1px solid #D9CEB8;}
.slides figcaption{font-family:"IBM Plex Mono",Consolas,monospace;font-size:7px;
  color:#8A8072;margin-top:4px;letter-spacing:0;line-height:1.4;word-break:break-word;}

.fold{position:absolute;left:0.72in;right:0.72in;bottom:0.26in;
  border-top:1px solid #D9CEB8;padding-top:7px;
  display:flex;justify-content:space-between;
  font-family:"IBM Plex Mono",Consolas,monospace;font-size:8px;letter-spacing:.13em;
  text-transform:uppercase;color:#8A8072;}

ul{margin:0 0 9px 17px;}
li{margin-bottom:4px;}
.kv{font-family:"IBM Plex Mono",Consolas,monospace;font-size:11px;background:#EFE7D5;
  padding:1px 5px;border-radius:2px;}
"""

HEAD = """<!doctype html><html><head><meta charset="utf-8">
<title>Du Bois Screening — Posting Packet</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800&family=IBM+Plex+Mono:wght@400;500;600&family=Newsreader:ital,wght@0,400;0,500;0,600;1,400&display=swap">
<style>""" + CSS + "</style></head><body>"


def fold(n):
    return (f'<div class="fold"><span>Celebrate! Maya Project &middot; '
            f'Du Bois screening</span><span>{n}</span></div>')


def esc(t):
    return html.escape(t)


def cover():
    return f"""<div class="page">
<div class="eyebrow">Stories That Change the World &middot; Posting packet &middot; 11 September 2026</div>
<h1>W.E.B. Du&nbsp;Bois<br><em>Rebel with a Cause</em></h1>
<div class="rule"></div>
<p class="lede">Five posts, ready to go. Every picture now carries the CALS, Celebrate! Maya Project
and Netflix logos, and every caption sends people to the Eventbrite page. Nothing here needs to be
designed or written again &mdash; it is copy, paste, post.</p>

<div class="facts">
  <div><dt>Date</dt><dd>Friday, October&nbsp;9<br>2&ndash;5 p.m.</dd></div>
  <div><dt>Doors</dt><dd>1:30 p.m.</dd></div>
  <div><dt>Venue</dt><dd>CALS Ron Robinson<br>Theater, Little Rock</dd></div>
  <div><dt>Admission</dt><dd>Free</dd></div>
  <div><dt>Register</dt><dd class="mono" style="font-size:10.5px;letter-spacing:-.01em">{EB_SHORT}</dd></div>
</div>

<div class="hair"></div>

<h2>What changed since you last saw these</h2>
<div style="margin-top:12px">
<p><b>The logos are on.</b> CALS, Celebrate! Maya Project and Netflix now sit in a band under the
artwork on every single image &mdash; all five posts, every slide.</p>
<p>They sit <i>below</i> the artwork rather than on top of it for one reason. Every picture the film
sent already has its own credits printed across the bottom &mdash; the Du Bois signature, American
Masters, and PBS. Putting our logos over those would mean covering the film's own credits, which is
the one thing a partner will object to. Underneath, the logos are bigger, easier to read on a phone,
and nothing of the film's gets hidden.</p>
<p><b>The Eventbrite link replaced the email.</b> Every caption now says
<span class="kv">{EB_SHORT}</span> instead of asking people to email. Your inbox stops being the
RSVP list and Eventbrite starts counting heads for you &mdash; which is the number Robinson Theater
will want.</p>
<p><b>One thing still outstanding.</b> Rita's and Wade's photos did not come through with your
message &mdash; the attachments did not arrive on this end. Send them again and the two of them get
their own picture at the front of Post&nbsp;2 the same day. Everything else is finished and can go
out on schedule.</p>
</div>

<div class="note"><b>One small thing to fix on your side</b>
The Eventbrite page is titled <i>&ldquo;W.E.B. Du Bois: A Rebel with a Cause.&rdquo;</i> The film is
<i>&ldquo;Rebel with a Cause&rdquo;</i> &mdash; no &ldquo;A.&rdquo; That is how it reads on the
poster, on the PBS American Masters site, and on the film's other screening listings. It is one
field on the Eventbrite edit page and takes about thirty seconds. Worth doing before press picks
the listing up.</div>
{fold(1)}</div>"""


def how_to():
    return f"""<div class="page">
<div class="eyebrow">Section two</div>
<h2 style="font-size:40px;margin-top:6px">How to post one of these</h2>
<div class="rule" style="margin-top:12px"></div>
<p class="lede" style="font-size:15px">Short answer: yes, it is copy and paste. Two things go into
every post &mdash; a picture and some words. Both are in the folder that came with this PDF.</p>

<div class="hair"></div>
<h3 style="font-size:22px;margin-bottom:12px">The same five steps every time</h3>
<div class="steps">
  <div class="step"><b>Find the two files for that day.</b>
  In the <span class="kv">Images</span> folder, the picture is named for the post number and the
  date &mdash; for example <span class="kv">1 - Sept 14 - Announcement.png</span>. In the
  <span class="kv">Captions</span> folder, the words are named the same way, plus the app:
  <span class="kv">1 - Sept 14 - Instagram.txt</span>.</div>

  <div class="step"><b>Open the caption file and copy all of it.</b>
  Double-click the <span class="kv">.txt</span> file &mdash; it opens in Notepad. Press
  <span class="kv">Ctrl&nbsp;+&nbsp;A</span> to select everything, then
  <span class="kv">Ctrl&nbsp;+&nbsp;C</span> to copy. On a Mac that is
  <span class="kv">&#8984;&nbsp;A</span> then <span class="kv">&#8984;&nbsp;C</span>.</div>

  <div class="step"><b>Start a new post in the app and choose the picture.</b>
  Every app works the same way here: look for the <b>+</b> or <b>Create post</b> button, then pick
  the picture from your files. Do not crop it &mdash; it is already the right shape.</div>

  <div class="step"><b>Paste the words.</b>
  Tap into the caption box and press <span class="kv">Ctrl&nbsp;+&nbsp;V</span>
  (<span class="kv">&#8984;&nbsp;V</span> on a Mac), or press and hold and choose
  <b>Paste</b> on a phone. The hashtags at the bottom are part of the caption &mdash; leave them in.</div>

  <div class="step"><b>Post it.</b>
  That is the whole job. Nothing needs to be resized, and nothing needs to be written.</div>
</div>

<div class="note"><b>Two posts have more than one picture</b>
Post&nbsp;3 on September&nbsp;22 is four pictures in one post, not one &mdash; people swipe through
them. When you pick the picture, choose <b>Select multiple</b> (Instagram) or just add all four
(Facebook, LinkedIn), and add them <b>in order: Slide 1, Slide 2, Slide 3, Slide 4.</b> One caption
covers all four. Post&nbsp;2 works the same way, with two pictures.</div>
{fold(2)}</div>

<div class="page">
<div class="eyebrow">Section two, continued</div>
<h2 style="font-size:40px;margin-top:6px">The three apps</h2>
<div class="rule" style="margin-top:12px"></div>
<p class="lede" style="font-size:15px">The five steps are the same everywhere. These are the only
differences, and only the first one needs anything done about it.</p>

<div class="hair"></div>

<div class="plat"><span class="tag">Phone only</span><h3>Instagram</h3>
<p><b>Instagram does not allow clickable links in a caption.</b> That is an Instagram rule, not
something we can write around. So the Instagram captions say <i>&ldquo;registration link in our
bio&rdquo;</i> instead of printing the address.</p>
<p><b>Do this once, today:</b> open Instagram &rarr; your profile &rarr; <b>Edit profile</b> &rarr;
<b>Website</b> or <b>Links</b> &rarr; paste <span class="kv">{EB_URL}</span> &rarr; Save. It stays
there until October 9 and covers all five posts.</p>
<p>Instagram posts have to be made from the phone app, not a computer.</p></div>

<div class="plat"><span class="tag">Phone or computer</span><h3>Facebook</h3>
<p>The link is written into the caption and Facebook makes it clickable on its own. After you paste,
Facebook may show a link preview box underneath &mdash; <b>close it</b> by clicking the small
<b>&times;</b> on the preview. Otherwise it will show the link picture instead of ours.</p></div>

<div class="plat"><span class="tag">Phone or computer</span><h3>LinkedIn</h3>
<p>Same as Facebook &mdash; the link is in the caption and it is clickable. LinkedIn has its own
caption for each post, written a little differently for that audience. Use the file that says
LinkedIn, not the Facebook one.</p></div>

<div class="hair"></div>
<h3 style="font-size:22px;margin-bottom:10px">If something goes wrong</h3>
<p><b>The picture looks cropped or cut off.</b> The app zoomed it. Look for the small
&ldquo;expand&rdquo; or &ldquo;fit&rdquo; arrows in the corner of the picture before you post, and
tap them once. The pictures are already the right shape for all three apps.</p>
<p><b>The caption lost its line breaks.</b> Paste into the caption box directly rather than into a
comment field, and do not paste from a phone email app &mdash; use the <span class="kv">.txt</span>
file.</p>
<p><b>You posted the wrong one.</b> Delete it and post again. Nothing is scheduled or automatic;
none of this posts itself.</p>

<div class="note"><b>The rest of this PDF</b>
One page per post, in the order they go out &mdash; five pages, starting on the next one. Each shows
the picture, the words, and which file is which. Print them if it is easier to work from paper.</div>
{fold(3)}</div>"""


def post_page(post, page_no):
    imgs = [(n, os.path.join(OUT, f)) for f, n in
            zip(post["images"], post["imgnames"]) if os.path.isfile(os.path.join(OUT, f))]
    # Post 2 ships the fallback single card only while the headshots are missing.
    if post["n"] == 2 and len(imgs) > 1:
        imgs = [i for i in imgs if "Slide" in i[0]]

    # Instagram and Facebook run the same words; only the registration line
    # differs, because Instagram will not make a caption link clickable. Print
    # that caption once and say so, rather than printing it twice.
    ig, fb, li = (post["captions"][p]() for p in PLATFORMS)

    social = (
        f'<div class="caption-box"><div class="hd"><h3>Instagram &amp; Facebook</h3>'
        f'<span>{post["slug"]} - Instagram.txt &middot; Facebook.txt</span></div>'
        f'<div class="caption-body">{esc(fb)}</div>'
        f'<div class="alt">On Instagram that registration line reads '
        f'<b>&ldquo;Free. Registration link in our bio.&rdquo;</b> instead of the web address &mdash; '
        f'already written that way in the Instagram file. Everything else is identical.</div></div>'
    )
    if li.strip() == fb.strip():
        linked = ('<div class="caption-box"><div class="hd"><h3>LinkedIn</h3>'
                  f'<span>{post["slug"]} - LinkedIn.txt</span></div>'
                  '<div class="alt" style="border:0;padding:0;margin:0">Same words as above. '
                  'Use the LinkedIn file so you do not have to retype anything.</div></div>')
    else:
        linked = (f'<div class="caption-box"><div class="hd"><h3>LinkedIn</h3>'
                  f'<span>{post["slug"]} - LinkedIn.txt</span></div>'
                  f'<div class="caption-body">{esc(li)}</div></div>')

    # The image row and the Instagram/Facebook caption share the top of the page;
    # LinkedIn runs full width underneath, where the lines are shorter and it fits.
    if len(imgs) > 1:
        strip = '<div class="slides">' + "".join(
            f'<figure><img src="{uri(p)}" alt="">'
            f'<figcaption>{esc(n)}</figcaption></figure>'
            for n, p in imgs) + "</div>"
        layout = strip + social + linked
    else:
        n, p = imgs[0]
        layout = (f'<div class="cols"><div class="col-img"><img src="{uri(p)}" alt="">'
                  f'<div class="cap">{esc(n)}</div></div>'
                  f'<div class="col-txt">{social}</div></div>{linked}')

    note = (f'<div class="alt" style="margin-top:10px">{post["note"]}</div>'
            if post.get("note") else "")

    return f"""<div class="page">
<div class="post-head">
  <div class="pnum">{post["n"]}</div>
  <div class="meta"><h2>{post["title"]}</h2><div class="job">{post["job"]}</div></div>
  <div class="when"><b>{post["date"]}</b>Instagram &middot; Facebook<br>LinkedIn</div>
</div>
{layout}
{note}
{fold(page_no)}</div>"""


README = """W.E.B. DU BOIS: REBEL WITH A CAUSE
Stories That Change the World - Friday, October 9, 2026
CALS Ron Robinson Theater, Little Rock - 2 to 5 p.m., doors 1:30 - Free
Register: https://www.eventbrite.com/e/1999852412400

------------------------------------------------------------------
WHAT IS IN THIS FOLDER
------------------------------------------------------------------

DuBois-Posting-Packet.pdf
    Start here. It shows every post, the picture that goes with it,
    the words to use, and how to post it. Eight pages.

The Images folder
    The pictures. One for each post, named by post number and date.
    All five posts carry the CALS, Celebrate! Maya Project and
    Netflix logos underneath the artwork.

The Captions folder
    The words. One file for each post, for each app. Open the file,
    select all, copy, and paste it into the caption box.

------------------------------------------------------------------
THE SCHEDULE
------------------------------------------------------------------

  1   Mon, Sept 14   The Announcement
  2   Thu, Sept 17   The Conversation            (2 pictures)
  3   Tue, Sept 22   In His Own Words            (4 pictures)
  4   Tue, Sept 29   Free, At the Library
  5   Fri, Oct 9     Day-of reminder, 8 a.m.

Posts 2 and 3 are carousels - more than one picture in a single
post. Upload them in the order they are numbered.

------------------------------------------------------------------
TWO THINGS TO DO BEFORE POST 1 GOES OUT ON SEPTEMBER 14
------------------------------------------------------------------

1.  Put the Eventbrite link in the Instagram bio. Instagram does not
    allow clickable links inside a caption, so the link lives in the
    profile instead. Instagram -> your profile -> Edit profile ->
    Website -> paste the link above -> Save. Do it once; it covers
    all five posts.

2.  Fix the Eventbrite page title. It currently reads "W.E.B. Du
    Bois: A Rebel with a Cause." The film is "Rebel with a Cause" -
    no "A." One field on the Eventbrite edit page.

------------------------------------------------------------------
STILL NEEDED FROM YOU
------------------------------------------------------------------

1.  Sign-off on Post 4 (Sept 29) from CALS and from Netflix. That
    post names both organizations and says what each one gave. Send
    them the words before it goes up. Partners rarely mind being
    thanked; they mind being described.

2.  A media contact for the press release. It still reads
    "[Name], [Phone], [Email]" and cannot go to a newsroom that way.

Rita's and Wade's photos are in. They were inside the two Word
documents you sent, so nothing further is needed - Post 2 now opens
with a card of the two of them.

If you have the original photo files rather than the ones inside
the Word documents, send them and the card gets sharper. It is not
a blocker; what is there now works.

Photo of Rita Coburn by Megan Schmidt - that credit is in the
caption file for Post 2.

Questions: celebratingmaya@gmail.com
"""


def write_captions():
    if os.path.isdir(CAPDIR):
        shutil.rmtree(CAPDIR)
    os.makedirs(CAPDIR)
    n = 0
    for post in POSTS:
        for plat in PLATFORMS:
            path = os.path.join(CAPDIR, f'{post["slug"]} - {plat}.txt')
            with open(path, "w", encoding="utf-8-sig", newline="\r\n") as fh:
                fh.write(post["captions"][plat]())
            n += 1
    return n


def copy_images():
    if os.path.isdir(IMGDIR):
        shutil.rmtree(IMGDIR)
    os.makedirs(IMGDIR)
    n = 0
    for post in POSTS:
        for src, name in zip(post["images"], post["imgnames"]):
            s = os.path.join(OUT, src)
            if os.path.isfile(s):
                shutil.copy2(s, os.path.join(IMGDIR, name))
                n += 1
    return n


def write_readme():
    """The plain-English cover note.

    It lives here, not as a loose file in deliverable/, because deliverable/
    is rebuilt from scratch on every run -- a hand-kept file in there is one
    `rm -rf` from gone, and it went once.
    """
    path = os.path.join(DELIV, "READ-ME-FIRST.txt")
    with open(path, "w", encoding="utf-8-sig", newline="\r\n") as fh:
        fh.write(README)
    return path


def write_zip():
    """Zip the deliverable. Part of the build, not a step someone remembers.

    The shipped zip was assembled by hand through v4. That is the same shape of
    mistake as the hand-kept READ-ME-FIRST.txt that packet.py deleted and nobody
    noticed until it was recovered out of an old zip: anything the client
    receives has to be produced by the thing that builds it, or the two drift.
    Stale zips are removed so the newest file is the only file.
    """
    stamp = datetime.date.today().isoformat()
    zpath = os.path.join(HERE, f"DuBois-Posts-Final-{stamp}.zip")
    for old_zip in glob.glob(os.path.join(HERE, "DuBois-Posts-Final-*.zip")):
        if os.path.abspath(old_zip) != os.path.abspath(zpath):
            os.remove(old_zip)
    if os.path.isfile(zpath):
        os.remove(zpath)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        # Root files first, then the two folders -- the order the client reads.
        for name in ("DuBois-Posting-Packet.pdf", "READ-ME-FIRST.txt"):
            z.write(os.path.join(DELIV, name), name)
        for folder in ("Captions", "Images"):
            for name in sorted(os.listdir(os.path.join(DELIV, folder))):
                z.write(os.path.join(DELIV, folder, name), f"{folder}/{name}")
    return zpath


def main():
    os.makedirs(DELIV, exist_ok=True)
    ncap = write_captions()
    nimg = copy_images()
    write_readme()

    pages = [cover(), how_to()]
    for i, post in enumerate(POSTS):
        pages.append(post_page(post, i + 4))
    doc = HEAD + "\n".join(pages) + "</body></html>"

    src = os.path.join(HERE, "DuBois-Posting-Packet.html")   # source, not shipped
    with open(src, "w", encoding="utf-8") as fh:
        fh.write(doc)

    pdf = os.path.join(DELIV, "DuBois-Posting-Packet.pdf")
    # Same Chrome behaviour build.py works around: capture_output=True never
    # returns, because a lingering child holds the stdout handle open long after
    # the PDF is on disk. The file is the completion signal, not the exit code.
    if os.path.isfile(pdf):
        os.remove(pdf)
    # A fresh profile per run. A reused one can still be held by a Chrome that
    # outlived the last build, and Chrome then exits without writing anything.
    profile = tempfile.mkdtemp(prefix="dubois-packet-")
    proc = subprocess.Popen(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--no-pdf-header-footer", "--virtual-time-budget=20000",
         f"--user-data-dir={profile}",
         f"--print-to-pdf={pdf}", "file:///" + src.replace("\\", "/")],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.monotonic() + 300
        stable, last = 0, -1
        while time.monotonic() < deadline:
            if proc.poll() is not None and os.path.isfile(pdf):
                break
            size = os.path.getsize(pdf) if os.path.isfile(pdf) else -1
            stable = stable + 1 if (size > 0 and size == last) else 0
            last = size
            if stable >= 3:
                break
            time.sleep(0.5)
    finally:
        if proc.poll() is None:
            proc.kill()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
    shutil.rmtree(profile, ignore_errors=True)
    if not os.path.isfile(pdf) or os.path.getsize(pdf) == 0:
        raise RuntimeError("chrome produced no packet PDF")

    print(f"  {nimg} images  -> deliverable/Images/")
    print(f"  {ncap} captions -> deliverable/Captions/")
    print(f"  {os.path.getsize(pdf)//1024} KB -> deliverable/DuBois-Posting-Packet.pdf")
    print("  READ-ME-FIRST.txt -> deliverable/")

    zpath = write_zip()
    print(f"  {os.path.getsize(zpath)//1024} KB -> {os.path.basename(zpath)}")


if __name__ == "__main__":
    main()
