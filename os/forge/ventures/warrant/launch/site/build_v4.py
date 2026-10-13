import shutil, pathlib
src = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS/os/forge/warrant-site/index.html")
out = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS/os/forge/ventures/warrant/launch/site/index.html")
shutil.copy("C:/Users/lionelke/Downloads/JARVIS/os/forge/warrant-site/console.html",
            "C:/Users/lionelke/Downloads/JARVIS/os/forge/ventures/warrant/launch/site/console.html")
t = src.read_text(encoding="utf-8")

def rep(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)

# robots: keep unpublished/unindexed until Kenneth flips it
rep('<title>WARRANT</title>',
    '<title>WARRANT</title>\n<!-- v4: public-READY, NOT published. Remove the next meta line at launch, after Kenneth ratifies the unlock. -->\n<meta name="robots" content="noindex,nofollow">')

# design-partner interest path (new strings, listed in the diff notes)
rep('''      <p><strong>Most useful to us:</strong> Someone who owns product security, or who would be on the hook when the 24-hour clock starts.</p>
    </div>''',
'''      <p><strong>Most useful to us:</strong> Someone who owns product security, or who would be on the hook when the 24-hour clock starts.</p>
      <p class="dp"><strong>Design-partner interest:</strong> Write to <span class="ct">[CONTACT TBD]</span> and tell us what you make and who owns product security.</p>
    </div>''')
rep('.cta .copy p strong{color:var(--text);font-weight:600}',
    '.cta .copy p strong{color:var(--text);font-weight:600}\n.cta .copy .dp{border-top:1px solid var(--line);padding-top:18px}\n.cta .copy .ct{font-family:var(--f-mono);color:var(--signal-ink)}')
# nav: add an interest link target is same #partners; no new nav string needed.
out.write_text(t, encoding="utf-8")
print("ok", len(t))
