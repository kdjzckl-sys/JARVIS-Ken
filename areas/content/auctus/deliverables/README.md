# CTA deliverables

Every Auctus post that says "Reply X and I will send you Y" needs a Y that exists
before the post goes up. This folder is where Y lives.

**The rule: no CTA ships without its deliverable finished and sitting here.** A
one-word reply is the conversion event for this whole content lane — the reply is
what turns a reader into a named person in the pipeline. Landing that reply on a
promise you then have to go and write is the most expensive miss available, because
it is the one moment the reader was definitely paying attention.

| Deliverable | Reply token | Post |
|---|---|---|
| `clock-deadline-inventory.md` | CLOCK | 2026-09-15 · The Bottleneck: Real Estate Issue 03, The Filing Clock |
| `jarvis-skeleton.md` | JARVIS | 2026-09-15 · How I built JARVIS |

`jarvis-skeleton.md` also ships as a designed PDF (`jarvis-skeleton.pdf`) for the
recipients who ask for something forwardable. The PDF is rendered from
`jarvis-skeleton.html`, not hand-built — if the markdown or the repo counts on the
cover change, edit the HTML and re-render:

```
chrome --headless=new --no-pdf-header-footer   --print-to-pdf=jarvis-skeleton.pdf jarvis-skeleton.html
```

## How they get sent

By hand, by Kenneth, in the LinkedIn DM thread the reply opens. Nothing here is
auto-sent — same rule as everywhere else in the stack.

Paste as text in the DM rather than attaching a file. A file is a download
decision; text is read in the thread. If the recipient asks for something
forwardable, then send the file.

## What makes one of these good

- **It delivers the itemised parts the CTA promised, in that order.** The post said
  three things; the document has three parts with those headings. A reader checking
  whether you delivered should not have to hunt.
- **It is usable without you.** Give away the diagnostic thinking; sell the
  diagnostic. Someone should be able to run the whole thing alone and get value,
  and still see why a second pair of eyes helps.
- **No invented numbers.** Same hard constraint as the reels and the newsletter: no
  dollar figure and no time-saved figure that isn't measured and sourced. These
  documents are read by the most skeptical readers in the funnel — the ones who
  bothered to reply.
- **It ends with one specific, free, low-friction offer.** Not a call. Something
  that gets the artifact back in your hands so you learn what they actually have.

## After it's sent

Log the reply as a touch against the contact, and register the post in the ground
truth store (`log-post.ps1 register`) so the outcome can be scored later. A
deliverable sent and never traced to a call is invisible to the learning layer.
