#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Page bodies for the Celebrate! Maya Project site. Run this to build."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_site import (layout, give_card, signup, DUBOIS_FACTS, SITE,
                      EVENTBRITE, GOFUNDME, CASHAPP, GIVEBUTTER,
                      EMAIL, ADDRESS, EIN, BASE)

MISSION = ("The Celebrate! Maya Project promotes the life, contributions, and history of "
           "Dr.&nbsp;Maya Angelou through our work with children and communities of Arkansas. "
           "We seek ways to educate, advocate, and promote literacy and humanities by teaching "
           "the history of literary icon, Maya Angelou.")

PARTNERS = [
 "William J. Clinton Presidential Center","Local Magazine","Oxford American","Dumas Clarion",
 "Texarkana Gazette","Today's Communique","Arkansas Humanities Council",
 "National Endowment for the Humanities","Little Rock School District",
 "Don and Audrey Evans Education Fund","Holmes Philanthropic Fund",
 "William J. Clinton Birthplace &amp; Museum","Southwest AR Arts","AR Black History Commission",
 "Project Launch Delta Sigma Theta-Blytheville Alumnae Chapter","Dumas High School",
 "Union Pacific Railroad","AR Community Foundation / Facebook","Thea Foundation","Bodcaw Bank",
 "Mount St. Mary High School","International Women's Forum &mdash; Arkansas",
 "International Women's Forum &mdash; Oregon","Sweet Home Furnishings &amp; Elements",
 "Kearney Law Offices","Lafayette County School District",
 "Southwest Arkansas Planning and Development District","Mr. David Stowers",
 "ArtSpace, Minneapolis, MN","Nucor Steel, Arkansas","Crystal Bridges Arts Center",
 "Little Rock Police Department","Caged Bird Legacy, North Carolina",
 "Central Arkansas Library System","Mr. Bobby Roberts, Director",
 "Michael Mueller, Video Productions","UALR Institute on Race and Ethnicity",
 "Don Munro, Munro Foundation","Lafayette County High School","Onebanc, Little Rock",
 "James Schones, Atty","Dorothy Morris, Morris Foundation","Jerry Pavlas, Onebanc",
 "Gregory Hopkins, Hopkins Law Firm","Ellen Hart, Little Rock, AR",
 "The Pat Center, North Little Rock, AR","Arkansas Northeastern College, Blytheville, AR",
 "Hillary Clinton Children's Library, Little Rock","Nash Realtors, Little Rock, AR",
 "Bob J. Nash Associates, Little Rock, AR","Melissa and Drake Hawkins","Hanner Spence &amp; Green",
 "Paul and Mary Berry",
 "The African American Historical Commission of Camden and Southwest Arkansas",
 "Blytheville Public Schools","Mississippi County Arkansas Economic Opportunity Commission",
 "Kharis Grants","Mississippi County Library System","Blytheville Social Arts Club",
 "Arkansas Minority Health Commission","Mississippi County Juneteenth Celebration",
 "Marvell-Elaine High School","Osceola Public Schools",
 "Blytheville Community Samaritan Ministries","Lakeside School District, Lake Village, AR",
]

# ── Friends & supporters ─────────────────────────────────────────────────────
# Janis's "Add Funders and Supporters List.docx", supplied 2026-09-18. These are
# individuals; PARTNERS above is institutions, and the two render as separate
# groups on partners.html because that is how her document is headed
# ("Funders/Friends/Supporters/Partners").
#
# HOW THIS LIST WAS READ, BECAUSE IT MATTERS ON A DONOR PAGE
# Her document lost its column structure somewhere before it reached us: 14 of
# its 55 lines arrive as several donors flattened into one string with single
# spaces and no separator -- "Betty and Joe Bush Anabelle Tuck Imber" is two
# households, not one person. Word's XML has no tab, no cell and no break to
# recover them from, so the splits below were made BY HAND, not by an
# algorithm, and each one was checked against a name that appears elsewhere in
# her own material (the board roster she sent the same day) or is a documented
# Arkansas public figure. Three cases could not be settled that way and are
# listed in SITE-NOTES section 11.2 for her to confirm -- they are published as
# she wrote them rather than guessed at.
SUPPORTERS = [
 "Robert &amp; Donna Middaugh","Jerome and Faye Kearney","Mack and Donna McLarty",
 "Jude and Lorraine Kearney","Mr. and Mrs. Rodney Slater","Bobby &amp; Cathy Robertson",
 "Johnathan Gaiters","Mr. &amp; Mrs. Jamil Eniola","Carolyn Henderson Allen",
 "Denise Henderson","Jim and Audrey Evans",
 "Betty and Joe Bush","Anabelle Tuck Imber",
 "Jean and Rodney Block","Judy Ganson (NW)","Dr. Greenwood",
 "Jane and Lee Gordon","Grace and Brinck Kerr","Bart &amp; Alix Stafford",
 "Percy and Carolyn Malone","Mary Anne Salmon","Lynda Dixon",
 "Dr. Decue Fields","Wade Davis","Marsha Scott","Judy and Carlos Kearney-Ramos",
 "Ron and Nevada Copeland","Beverly and Curtis Morrow","Dr. Cherisse Jones Branch",
 "Dr. Todd Shields","Sybil Hampton","Ruth Shepherd","James Lee Witt","Dr. Jim Moore",
 "Sherman Tate","Herman &amp; Bobbette Davenport","Ruth and Jim Shephard","David Solomon",
 "Richard and Lydia Guild Simpson","Dorothy Morrison",
 "Clarice Miller","Kerry McCoy","Constance Stitt","Virgil Miller","Charles Stewart",
 "Chris and Adele Holmes","Dr. Albessie Thompson","Tamika Edwards",
 "Kara Wilkerson","Bruce Morrow","Ann Hill","Alix Stafford","Nan Camp","Karen Bryan",
 "Esther Silver Parker",
 "Dr. John Colbert","Kimberly Ayers Sharif","Tim &amp; Delisa Cooper",
 "Randy Freer &amp; Pam Haering","Anne Reynolds Robertson","Gina Radke",
 "Rupa Dash","Verna Myers","Berlinda Helms","Garbo Hearne","Dr. Ana Hunt",
 "Janetta Kearney","Tanja Enoch","Katti Gray","Stacey McAdoo","Vincent Tolliver",
 "Maria Hoskin","Syd Hayman","Erma Toney","Valecia Ootsey","Jack &amp; Sandy Kearney",
 "Clinton Museum &amp; Presidential Center","Saracen Casinos","Union Pacific",
 "Mayor Betty Copeland","AR Community Foundation","Southern Banc","Darren Peters",
 "Jerry Webster",
]

EXEC_BOARD = [
 ("Janis F. Kearney","President &amp; Founder &middot; Little Rock, AR"),
 ("Janetta Kearney","Hot Springs, AR"),
 ("Tanja Enoch","Little Rock, AR"),
 ("Dr. Ana Hunt","Little Rock, AR"),
 ("Carolyn Allen","Capital Campaign Chair &middot; Fayetteville, AR"),
 ("Maria Hoskins","Mayflower, AR"),
 ("Vincent Tolliver","Atlanta / LA"),
]
ADVISORY = [
 ("Dr. Cheryl Stuart","Lewisville, AR"),
 ("Lori Ducey","Little Rock, AR"),
 ("Sydne Hayman","Little Rock, AR"),
 ("Stacey McAdoo","Little Rock, AR"),
 ("Katti Gray","Little Rock / New York"),
]
# Janis's 2026-09-18 roster heads this group "Honorary Members", not
# "International" -- so the heading on about.html changed with it. Two of the
# four do not live abroad, which is presumably why she renamed it.
HONORARY = [
 ("Lencola Sullivan","The Netherlands"),
 ("Eartha Dunston","Washington, DC"),
 ("Champ Banks","Richmond, VA"),
 ("Tracy Chiles McGhee","Baltimore, MD"),
]
INTERNATIONAL = HONORARY   # back-compat for any caller not yet renamed


def roster(items):
    li = "".join(f"<li><b>{n}</b><small>{r}</small></li>" for n, r in items)
    return f'<div class="roster"><ul>{li}</ul></div>'


# ══════════════════════════════════════════════════════════════════ HOME ═════
HOME = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Stories That Change the World &middot; Next event</p>
      <h1>W.E.B. Du&nbsp;Bois<span class="sub">Rebel with a Cause</span></h1>
      <p class="hero-lede">The film is streaming. <strong>The conversation isn't.</strong>
        A free screening in Little Rock, then the director and a Netflix vice president
        take the stage.</p>
      <div class="hero-meta">
        <span><b>Friday, October 9</b></span><span>2&ndash;5 p.m. &middot; Doors 1:30</span>
        <span>CALS Ron Robinson Theater</span><span><b>Free</b></span>
      </div>
      <div class="cta-row">
        <a class="btn btn-primary" href="{EVENTBRITE}" rel="noopener">Reserve a seat</a>
        <a class="btn btn-ghost" href="dubois.html">Read about the film</a>
      </div>
      <p class="note" id="urgency" hidden></p>
    </div>
    <div class="poster-stage">
      <div class="poster" data-parallax="-26">
        <img src="assets/poster.jpg" width="900" height="1125" fetchpriority="high"
          alt="Key art for the documentary W.E.B. Du Bois: Rebel with a Cause. Du Bois sits at a paper-covered desk in a dark study, turned in profile.">
      </div>
    </div>
  </div>
</section>

{DUBOIS_FACTS}

<section class="band">
  <div class="wrap split wide-right">
    <div class="rv" style="display:grid;gap:18px">
      <figure class="figure" style="margin:0">
        <img src="assets/students.jpg" width="1400" height="788" loading="lazy"
          alt="Students writing at a table alongside an older volunteer during a Celebrate! Maya Project youth writing project.">
        <figcaption>Students at work in a Celebrate! Maya Project youth writing project.</figcaption>
      </figure>
      <figure class="figure" style="margin:0">
        <img src="assets/friendraiser.jpg" width="1400" height="787" loading="lazy"
          alt="Guests gathered on the steps and porch of a house for the first annual Celebrate! Maya Project FriendRaiser in 2015.">
        <figcaption>The first annual Celebrate! Maya Project FriendRaiser, 2015.</figcaption>
      </figure>
    </div>
    <div class="rv">
      <p class="eyebrow">Who we are</p>
      <h2 style="font-size:clamp(28px,4.2vw,46px);margin-top:12px">Taking Maya to Arkansas schools and communities.</h2>
      <p style="font-size:18.5px;color:var(--ink-2);margin-top:20px">{MISSION}</p>
      <p style="margin-top:20px"><a class="btn btn-ghost" href="about.html">Our story</a></p>
    </div>
  </div>
</section>

<section class="band band-2">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">What we do</p>
      <h2>Programs that put a child's name on a published page.</h2>
      <p>Since 2014, in schools and communities across Arkansas, with a particular
         commitment to the Delta.</p>
    </div>
    <div class="cards">
      <article class="card rv">
        <img src="assets/jp-workshop.jpg" width="640" height="480" loading="lazy"
          alt="Students gathered around a table with a workshop leader during a Celebrate! Maya Project Youth Writing and History Workshop.">
        <div class="card-body">
          <p class="tag">Writing History project</p>
          <h3>Students interview Arkansas historymakers</h3>
          <p>High school students interview Arkansas historymakers and write essays on
             their lives. Their work is published as a book and shared with the community.
             Little Rock Nine member Carlotta Walls LaNier, 2019 Arkansas Teacher of the
             Year Stacey McAdoo, Judge Wiley Branton&nbsp;Jr. and Grif Stockley have all
             coached students in the program.</p>
        </div>
      </article>
      <article class="card rv">
        <img src="assets/scholars.jpg" width="900" height="675" loading="lazy"
          alt="Celebrate! Maya Project poetry award winners seated together with Elliott Jones in a school gymnasium.">
        <div class="card-body">
          <p class="tag">Scholarships &amp; poetry awards</p>
          <h3>25 scholarships, 42 poetry awards &mdash; and counting</h3>
          <p>Poetry writing contests, art competitions and career-planning workshops for
             young people &mdash; and 25 scholarships and 42 poetry awards to date, helping
             children in the Arkansas Delta reach their college dreams.</p>
        </div>
      </article>
      <article class="card rv">
        <img src="assets/luncheon.jpg" width="1400" height="788" loading="lazy"
          alt="Guests seated at purple-clothed tables during a Celebrate! Maya Project luncheon.">
        <div class="card-body">
          <p class="tag">Community conversations</p>
          <h3>Public forums, film and fellowship</h3>
          <p>Screenings and community conversations &mdash; including
             <em>Maya Angelou: And Still I Rise</em>, whose director Rita Coburn we
             welcomed to Little Rock for Angelou's 90th birthday &mdash; plus annual
             awards, benefit concerts and the Day of Remembrance.</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="band band-dark">
  <div class="wrap">
    <div class="rv" style="max-width:840px">
      <p class="eyebrow">Planting Seeds and Growing Dreams</p>
      <h2 style="font-size:clamp(28px,4.2vw,46px);margin-top:12px">The Dr.&nbsp;Maya Angelou Remembrance &amp; Education Center.</h2>
      <p style="font-size:18.5px;margin-top:20px">And Outdoor Learning Pavilion &amp; Garden
        &mdash; in the Little Rock Central High School Historic District. A museum, a youth
        education annex and a community events center, built from the ground up.</p>
      <p style="margin-top:20px">Our ambitious goal is to open by April&nbsp;2028, to coincide
        with the worldwide celebration of Dr.&nbsp;Maya Angelou&rsquo;s 100th birthday.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="donate.html">Support the campaign</a>
        <a class="btn btn-ghost" href="campaign.html">See the plans</a>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">Events</p>
      <h2>What's next, and what just happened.</h2>
    </div>
    <div class="mt-l">
      <div class="ev rv">
        <div class="when">Fri, Oct 9<small>2026</small></div>
        <div>
          <span class="badge badge-now">Upcoming</span>
          <h3 class="mt-s"><em>W.E.B. Du Bois: Rebel with a Cause</em> &mdash; screening &amp; conversation</h3>
          <p>The PBS American Masters documentary, free at the CALS Ron Robinson Theater,
             followed by director Rita Coburn in conversation with Netflix vice president
             Wade Davis. A fundraising reception at the Darragh Center follows.</p>
        </div>
        <div class="act"><a class="btn btn-outline" href="dubois.html">Details</a></div>
      </div>
      <div class="ev past rv">
        <div class="when">Thu, Apr 16<small>2026</small></div>
        <div>
          <span class="badge badge-past">Past</span>
          <h3 class="mt-s">&ldquo;Still We Rise&rdquo; Spirit of Maya Awards Luncheon</h3>
          <p>Held at the Great Hall, Clinton Presidential Center. Honorees: actress and
             comedian Phyllis Yvonne Stickney, and civil rights leader Daisy L. Gatson
             Bates, posthumously. Music by the JJ Adams Jazz group.</p>
        </div>
        <div class="act"></div>
      </div>
      <div class="ev past rv">
        <div class="when">Apr 11&ndash;12<small>2026</small></div>
        <div>
          <span class="badge badge-past">Past</span>
          <h3 class="mt-s"><em>Life Doesn't Frighten Me</em>, a play</h3>
          <p>A children's production adapted from Maya Angelou's 1993 poem, commissioned
             from St. Louis' Metro Theater Company. Free admission, at UA-Pulaski Tech's
             Chart Theater and Lafayette County High School.</p>
        </div>
        <div class="act"></div>
      </div>
    </div>
    <p class="mt-l"><a class="btn btn-ghost" href="events.html">All events</a></p>
  </div>
</section>

<section class="band-sm band-2">
  <div class="wrap center">
    <p class="eyebrow">A few of our funders and supporters</p>
    <p style="color:var(--ink-2);max-width:60ch;margin:22px auto 0">
      More than sixty organisations have supported this work &mdash; among them the
      Clinton Presidential Center, the National Endowment for the Humanities, the
      Arkansas Humanities Council, the Central Arkansas Library System and
      Crystal Bridges.</p>
    <p class="mt-m"><a class="btn btn-ghost" href="partners.html">Our funders and supporters</a></p>
  </div>
</section>

<section class="band">
  <div class="wrap narrow center">
    <p class="eyebrow">Stay up to date</p>
    <h2 style="font-size:clamp(26px,3.6vw,40px);margin-top:12px">Add impact to your inbox.</h2>
    <p style="color:var(--ink-2);margin-top:16px">News about programs, events and the campaign.</p>
    {signup('home')}
  </div>
</section>
"""

# ═══════════════════════════════════════════════════════════════ DU BOIS ═════
DUBOIS = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Stories That Change the World</p>
      <h1>W.E.B. Du&nbsp;Bois<span class="sub">Rebel with a Cause</span></h1>
      <p class="hero-lede">The film is streaming. <strong>The conversation isn't.</strong>
        One afternoon, one room, and the two people who can tell you what it took to make it.</p>
      <div class="hero-meta">
        <span><b>Friday, October 9</b></span><span>2&ndash;5 p.m. &middot; Doors 1:30</span>
        <span>CALS Ron Robinson Theater</span><span><b>Free</b></span>
      </div>
      <div class="cta-row">
        <a class="btn btn-primary" href="{EVENTBRITE}" rel="noopener">Reserve a seat</a>
        <a class="btn btn-ghost" href="#reception">Join the reception</a>
      </div>
      <p class="note" id="urgency" hidden></p>
    </div>
    <div class="poster-stage">
      <div class="poster" data-parallax="-26">
        <img src="assets/poster.jpg" width="900" height="1125" fetchpriority="high"
          alt="Key art for the documentary W.E.B. Du Bois: Rebel with a Cause. Du Bois sits at a paper-covered desk in a dark study, turned in profile. An American Masters and PBS credit block runs beneath the title.">
      </div>
    </div>
  </div>
</section>

{DUBOIS_FACTS}

<section class="band band-dark" id="film">
  <div class="wrap film-grid">
    <div class="rv">
      <p class="eyebrow">The film</p>
      <h2 style="font-size:clamp(28px,4.2vw,46px);margin-top:12px">Ninety-five years of refusing the terms he was handed.</h2>
      <p style="margin-top:20px;font-size:19px;line-height:1.55">Born five years after the
        Emancipation Proclamation. Died in Ghana on the eve of the 1963 March on Washington.
        In between: Fisk, a Harvard doctorate in 1895 &mdash; the first the institution ever
        awarded a Black man &mdash; <em>The Souls of Black Folk</em>, the Niagara Movement,
        the NAACP, and sixty years of writing that has not stopped being current.</p>
      <div class="credits">
        <div class="credit"><div class="k">Narrated by</div><div class="v">Viola Davis</div></div>
        <div class="credit"><div class="k">Performances</div><div class="v">Common &middot; Courtney B. Vance &middot; Jeffrey Wright</div></div>
        <div class="credit"><div class="k">Director</div><div class="v">Rita Coburn</div></div>
        <div class="credit"><div class="k">Series</div><div class="v">PBS American Masters</div></div>
        <div class="credit"><div class="k">This screening</div><div class="v">Followed by a live conversation</div></div>
      </div>
    </div>
    <div class="film-art rv" data-parallax="-34">
      <img src="assets/quote.jpg" width="1000" height="1250" loading="lazy"
        alt="Du Bois at his desk beside his 1903 line from The Souls of Black Folk: the problem of the 20th century is the problem of the color line.">
    </div>
  </div>
</section>

<section class="band" id="conversation">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">The conversation</p>
      <h2>Then the room stays full.</h2>
      <p>When the credits roll, the director who made the film sits down with a Netflix
         vice president who was born in this state. That part isn't streaming anywhere,
         and it happens once.</p>
    </div>
    <div class="people">
      <article class="person rv">
        <div class="portrait"><img src="assets/rita.jpg" width="560" height="560" loading="lazy"
          alt="Rita Coburn, photographed in three-quarter profile."></div>
        <div>
          <h3>Rita Coburn</h3>
          <p class="role">Director and producer &middot; Peabody and Emmy winner</p>
          <p class="bio">She started as a production assistant at a Chicago television station
            in 1980. Four decades later she holds a Peabody and an Emmy, and a filmography
            &mdash; Maya Angelou, Marian Anderson, W.E.B. Du Bois &mdash; that reads as one
            long argument for putting Black American lives on the record at full length.</p>
          <p class="bio">The Peabody was for <em>Maya Angelou: And Still I Rise</em>. She
            directed and produced this film.</p>
          <p class="photo-credit">Photograph by Megan Schmidt.</p>
        </div>
      </article>
      <article class="person rv">
        <div class="portrait"><img src="assets/wade.jpg" width="560" height="560" loading="lazy"
          alt="Wade Davis, photographed resting his chin on his hand."></div>
        <div>
          <h3>Wade Davis</h3>
          <p class="role">Vice President, Netflix &middot; Former NFL player</p>
          <p class="bio">Born in Jacksonville, Arkansas, raised mostly in Denver, and still
            says his Southern roots live in soul food, gospel and the blues. He played
            professional football, became the NFL's first LGBT inclusion consultant, served
            as a national surrogate for President Obama, and taught at NYU.</p>
          <p class="bio">Coburn has spent years on the question of what a country owes the
            people inside it. Davis asks a narrower, harder version of it of the
            organizations he advises.</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="band band-2" id="reception">
  <div class="wrap give-grid">
    <div class="rv">
      <p class="eyebrow">After the conversation</p>
      <h2 style="font-size:clamp(28px,4.2vw,46px);margin-top:12px">A reception at the Darragh Center.</h2>
      <p style="font-size:19px;color:var(--ink-2);margin-top:18px">The screening is free and
        always will be. The reception that follows is how it gets paid for &mdash; and how the
        Celebrate! Maya Project keeps bringing work like this to Arkansas.</p>
      <p style="font-size:17px;color:var(--ink-2);margin-top:18px">Your gift supports the
        Project's capital campaign: a permanent home in Little Rock, and the literacy and
        humanities programming that runs out of it.</p>
      <p style="margin-top:22px"><span class="min-flag">Minimum gift of $100 to attend</span></p>
    </div>
    {give_card(min_amt=100,
               fine_extra=f"Giving by check? Make it out to Celebrate! Maya Project, {ADDRESS}.")}
  </div>
</section>

<section class="band-sm">
  <div class="wrap center">
    <p class="eyebrow">Presented by</p>
    <div class="logos rv">
      <a href="index.html" aria-label="Celebrate! Maya Project"><img src="assets/cmp.svg" alt="Celebrate! Maya Project"></a>
      <a href="https://cals.org/" rel="noopener" aria-label="Central Arkansas Library System"><img class="cals" src="assets/cals.png" alt="Central Arkansas Library System"></a>
      <img class="nf" src="assets/netflix.svg" alt="Netflix">
    </div>
    <p style="color:var(--ink-2);font-size:16px;margin-top:32px;max-width:54ch;margin-inline:auto">
      CALS is providing the Ron Robinson Theater. Netflix is bringing the film to a public
      audience here. Celebrate! Maya Project is convening it, as part of
      <em>Stories That Change the World</em>.</p>
  </div>
</section>

<section class="band band-2" id="visit">
  <div class="wrap">
    <div class="band-head rv"><p class="eyebrow">Plan your visit</p><h2>Getting there.</h2></div>
    <div class="contact-grid">
      <div class="rv">
        <h3>The screening</h3>
        <p><strong>CALS Ron Robinson Theater</strong><br>100 River Market Avenue<br>Little Rock, AR 72201</p>
        <p class="mt-s"><a class="lnk" href="https://maps.google.com/?q=CALS+Ron+Robinson+Theater,+100+River+Market+Ave,+Little+Rock,+AR+72201" rel="noopener">Open in Maps &rsaquo;</a></p>
      </div>
      <div class="rv">
        <h3>The reception</h3>
        <p><strong>CALS Darragh Center</strong><br>Main Library, 100 Rock Street<br>Little Rock, AR 72201</p>
        <p class="mt-s">A short walk across the CALS Library Square campus, immediately
          following the conversation.</p>
      </div>
      <div class="rv">
        <h3>Questions</h3>
        <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        <p class="mt-s">Registration is free and takes under a minute. Walk-ins are welcome
          while seats last &mdash; the theater holds 315.</p>
        <p class="mt-s"><a class="lnk" href="{EVENTBRITE}" rel="noopener">Reserve a seat &rsaquo;</a></p>
      </div>
    </div>
  </div>
</section>
"""

DUBOIS_SCHEMA = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ScreeningEvent",
"name":"W.E.B. Du Bois: Rebel with a Cause \\u2014 Screening and Conversation",
"description":"A free screening of the PBS American Masters documentary, followed by a live conversation between director Rita Coburn and Netflix vice president Wade Davis.",
"startDate":"2026-10-09T14:00:00-05:00","endDate":"2026-10-09T17:00:00-05:00",
"doorTime":"2026-10-09T13:30:00-05:00",
"eventStatus":"https://schema.org/EventScheduled",
"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
"image":"%s/assets/dubois-og.jpg","url":"%s/dubois.html",
"location":{"@type":"PerformingArtsTheater","name":"CALS Ron Robinson Theater",
 "address":{"@type":"PostalAddress","streetAddress":"100 River Market Avenue",
 "addressLocality":"Little Rock","addressRegion":"AR","postalCode":"72201","addressCountry":"US"}},
"organizer":{"@type":"Organization","name":"Celebrate! Maya Project","url":"%s/","email":"%s"},
"performer":[{"@type":"Person","name":"Rita Coburn","jobTitle":"Director and Producer"},
 {"@type":"Person","name":"Wade Davis","jobTitle":"Vice President, Netflix"}],
"offers":{"@type":"Offer","price":"0","priceCurrency":"USD",
 "availability":"https://schema.org/InStock","url":"%s","validFrom":"2026-09-14T00:00:00-05:00"},
"isAccessibleForFree":true,"maximumAttendeeCapacity":315}
</script>
""" % (BASE, BASE, BASE, EMAIL, EVENTBRITE)
