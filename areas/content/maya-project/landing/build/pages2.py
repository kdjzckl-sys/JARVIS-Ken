#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remaining page bodies + the writer. Run: py -3.14 build/pages2.py"""
import html as _html
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_site import (layout, give_card, signup, SITE, EVENTBRITE, GOFUNDME,
                      CASHAPP, GIVEBUTTER, EMAIL, ADDRESS, EIN, BASE)
from pages import (HOME, DUBOIS, DUBOIS_SCHEMA, PARTNERS, SUPPORTERS, EXEC_BOARD,
                   ADVISORY, HONORARY, roster, MISSION)
import posts
import prep_post_images
import prep_update_images
import prep_janis_photos
from posts import POST_URL, CARD_IMAGE

# ═════════════════════════════════════════════════════════════════ ABOUT ═════
ABOUT = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">About us</p>
    <h1>The history of the Celebrate! Maya Project</h1>
    <p class="lede">It began in Stamps, Arkansas &mdash; the town Maya Angelou called home
      for much of her childhood &mdash; with Arkansas' first and only recognition of
      Dr.&nbsp;Angelou's life and contributions.</p>
  </div>
</section>

<section class="band-sm">
  <div class="wrap split wide-right">
    <figure class="figure rv" style="margin:0">
      <img src="assets/remembrance.jpg" width="1200" height="801" loading="lazy"
        alt="The planning committee for the first Day of Remembrance, photographed outdoors in
             Stamps, Arkansas.">
      <figcaption>The planning committee for the first Day of Remembrance, Stamps,
        Arkansas.</figcaption>
    </figure>
    <div class="prose rv">
      <h2>Who we are</h2>
      <p>Our first celebration of Maya Angelou's life and legacy was held in Stamps,
        Arkansas &mdash; the place she called home during much of her childhood. In
        partnership with the city of Stamps, Arkansas' first and only recognition of
        Dr.&nbsp;Angelou's life and contributions was held at Lafayette County High School
        on October&nbsp;18,&nbsp;2014.
        The celebration was co-chaired by Stamps Mayor David Bright and Celebrate! Maya
        President Janis F. Kearney.</p>
      <p>In January 2015, the group applied for and became a certified exempt non-profit
        organization. The organization promotes Maya Angelou's life and legacy through
        public forums, writing, poetry and history workshops, and creative arts
        competitions. We seek to partner with schools throughout the state with a special
        emphasis on the Arkansas Delta regions, and feel it critical to enhance Arkansans'
        knowledge of their native daughter by sharing information about her half-century
        of works.</p>
      <p>Realizing that Maya Angelou is one of Arkansas and America's most renowned poets,
        teachers and authors, and a daughter of the Arkansas Delta, we believe it is
        important to take her life messages into the schools and the communities to help
        youth see themselves in her. As chronicled in her first memoir,
        <em>I Know Why the Caged Bird Sings</em>, her childhood was rife with racial and
        social challenges. In spite of her hardships, however, she rose beyond her
        surroundings. The children of the Arkansas Delta must do no less.</p>
    </div>
  </div>
</section>

<section class="band band-2">
  <div class="wrap prose rv">
    <h2>How we serve</h2>
    <p>Since its inception in 2014, the Celebrate! Maya Project continues to promote the
      life, contributions and history of Dr.&nbsp;Angelou, and to research and document her
      global contributions to share with the state of Arkansas. Most importantly, the
      Project continues to seek ways to educate Arkansas' youth about the ways in which
      this literary and humanities advocate continues to impact the country, the world,
      and the state of Arkansas.</p>
    <p>Out of this revelation of taking Maya to Arkansas' Delta communities, we named one
      of our first initiatives: the <strong>Still I Rise Delta Voices</strong> initiative.
      This community-and-schools initiative is our effort to broaden the perspectives of
      community learning. We strongly advocate that it takes a village for our children to
      experience success in learning, and in life.</p>

    <h2>Who we serve</h2>
    <p>Our over-arching focus is youth throughout the state of Arkansas, and we are
      especially attentive to the needs of youth in the Arkansas Delta region, where youth
      and their families remain most in need &mdash; economically, socially and
      educationally. We work with parents, community leaders, school leaders and educators,
      as well as other nonprofit organizations in the region.</p>
    <p>Our interest in serving the Delta is in response to the decades-long studies that
      tell us the student populations in America's Mississippi&ndash;Arkansas Delta regions
      are likely to be poorer, and have far less access to quality education, health and
      social services. This results far too often in students being less motivated to
      graduate from school, or to enter college. Another component of our project is to
      address the fact that these students are less likely to be exposed to historical and
      inspirational figures such as Dr.&nbsp;Maya Angelou &mdash; and others who look like
      them, and who can inspire them to reach beyond their day-to-day realities.</p>
    <p>We know that where there is poverty, there is a scarcity of dreams and hopes. When
      youth are exposed to the stories and the history of men and women whose childhoods
      also represented obstacles, they are more likely to hope and to dream that they, too,
      can succeed in life.</p>
    <blockquote>The ache of home lives in all of us, the safe place where we can go as we
      are and not be questioned.<cite>Maya Angelou</cite></blockquote>
  </div>
</section>

<section class="band">
  <div class="wrap split wide-right">
    <figure class="figure rv" style="margin:0">
      <img src="assets/janis.jpg" width="800" height="795" loading="lazy"
        alt="Janis F. Kearney, founder and president of the Celebrate! Maya Project.">
    </figure>
    <div class="prose rv">
      <p class="eyebrow">Meet the founder</p>
      <h2 style="margin-top:12px">Janis F. Kearney</h2>
      <p class="lead">President &amp; Founder. Passionate about literacy, children, writing,
        creating stories, history, teaching, coaching and sharing new stories with the world.</p>
      <p>Janis F. Kearney is an author, book publisher, and writing instructor. Born to
        southeast Arkansas cotton sharecroppers, Janis attended Gould Public Schools and
        graduated from the University of Arkansas at Fayetteville with a B.A. in Journalism.</p>
      <p>Her career includes publishing the historical <em>Arkansas State Press</em>
        newspaper, founded by her mentor and shero Daisy Lee Gatson Bates and her husband
        L.C. Bates; and serving as personal diarist to President William J. Clinton for five
        of his eight years as President.</p>
      <p>In 2014, after Maya Angelou's death, Janis invited women around the state to join
        her in founding the Celebrate! Maya Project.</p>
    </div>
  </div>
</section>

<section class="band band-2" id="board">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">Leadership</p>
      <h2>Our executive and advisory boards.</h2>
    </div>
    <div class="rv mt-l">
      <h3 style="font-size:20px">Executive Board</h3>
      {roster(EXEC_BOARD)}
    </div>
    <div class="rv" style="margin-top:48px">
      <h3 style="font-size:20px">Advisory Board</h3>
      {roster(ADVISORY)}
    </div>
    <div class="rv" style="margin-top:48px">
      <h3 style="font-size:20px">Honorary Members</h3>
      {roster(HONORARY)}
    </div>
  </div>
</section>
"""

# ══════════════════════════════════════════════════════════════ CAMPAIGN ═════
# Janis, 2026-09-17: the Maya House initiative is now the Dr. Maya Angelou
# Remembrance & Education Center and Outdoor Learning Pavilion & Garden, and the
# three components below are HER OWN WORDS, carried over verbatim. The previous
# six-item list described rooms inside a 92-year-old house that has since been
# destroyed; it is not adapted, it is replaced.
PLANS = [
 ("A museum", "honoring Maya Angelou's childhood experiences in Arkansas, her literary "
              "journey, and her many humanities, social justice, and civil rights contributions"),
 ("A youth education annex", "for educational events and student workshops focused on "
                             "literacy, youth leadership, arts, and cultural enrichment"),
 ("A community events center", "designed for public programming, performances, exhibits, "
                              "lectures, and cross-generational conversations"),
]
CENTER = "Dr.&nbsp;Maya Angelou Remembrance &amp; Education Center and Outdoor Learning Pavilion &amp; Garden"


def components():
    return "".join(f"<li><strong>{a}</strong> {b}.</li>" for a, b in PLANS)

CAMPAIGN = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Planting Seeds and Growing Dreams</p>
    <h1>The Dr.&nbsp;Maya Angelou Remembrance &amp; Education Center</h1>
    <p class="lede">And Outdoor Learning Pavilion &amp; Garden &mdash; within the Little Rock
      Central High School Historic District. The first home the Celebrate! Maya Project has
      ever had, built from the ground up.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="donate.html">Give to the campaign</a>
      <a class="btn btn-ghost" href="#plans">What it will hold</a>
    </div>
  </div>
</section>

<section class="band-sm">
  <div class="wrap prose rv">
    <h2>We need your help</h2>
    <blockquote>Never before has the Celebrate! Maya Project had a place to call our own.
      With your help, we will.</blockquote>
    <p>We look forward to working with the state, city, Arkansas communities and corporate
      communities as we move to our next step towards establishing the Angelou Remembrance
      Center, and Outdoors Learning Pavilion &amp; Garden, in Fall&nbsp;2026.</p>
    <p>Since our start in 2014, the Celebrate! Maya Project has shared the life and works of
      Maya Angelou through programs that strengthen literacy among Arkansas youth. It's now
      time to plant the seeds to expand our work: we're building a Celebrate! Maya Project
      home, and we need your help.</p>
    <p>Our programs include history immersion projects, where high school students interview
      Arkansas historymakers and pen essays on their life &mdash; a published book of their
      work is shared with the community. Little Rock Nine member Carlotta Walls LaNier, 2019
      Arkansas Teacher of the Year Stacey McAdoo, Judge Wiley Branton&nbsp;Jr. and Grif
      Stockley are just a few Arkansans who have coached students in the program.</p>
    <p>We've presented community conversations on the documentary
      <em>Maya Angelou: And Still I Rise</em>, and welcomed the film's director, Rita Coburn,
      to Little Rock for our celebration of Angelou's 90th birthday. Our partnership with the
      Coretta Scott King Center presented Little Rock Nine member Minnijean Brown Trickey. We
      hold poetry writing contests for youth, and we've awarded 25 scholarships and 42
      poetry awards, helping children in the Arkansas Delta realize their college dreams.</p>
    <p>For years our partners across the state have shared their space for our programs. We
      chose the Little Rock Central High School Historic District because we want this to be a
      place where all citizens within the community can come together for learning and
      fellowship.</p>
    <blockquote>The desire to reach the stars is ambitious. The desire to reach the heart is
      wise.<cite>Maya Angelou</cite></blockquote>
  </div>
</section>

<section class="band band-2" id="plans">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">The building</p>
      <h2>What the Center will hold.</h2>
      <p>The Maya Angelou Remembrance and Education Center and Outdoors Learning Pavilion
        &amp; Garden, located within the Little Rock Central High School Historic District,
        will include:</p>
    </div>
    <div class="prose rv mt-l" style="max-width:none">
      <ul style="max-width:820px">
        {components()}
      </ul>
      <p style="margin-top:28px">Our ambitious goal is to open the Maya Angelou Remembrance
        Center &amp; Outdoor Learning Pavilion and Garden by <strong>April 2028</strong>, to
        coincide with the worldwide celebration of Dr.&nbsp;Maya Angelou's 100th birthday.</p>
      <p style="margin-top:18px">As a thank you, your name will be recognized on the site.
        Every gift makes a difference.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap prose rv">
    <p class="eyebrow">A message from our campaign chair</p>
    <h2 style="margin-top:12px">Carolyn Allen</h2>
    <p class="note" style="margin-top:6px">Chair, Celebrate! Maya Project Capital Campaign.
      Written at the launch of the campaign, June 2022, when the plan was to renovate an
      existing house. That house has since been destroyed and the Project is now building
      from the ground up; her letter is reproduced as she wrote it.</p>
    <p>&ldquo;The Celebrate! Maya Project embarked on a first: a launch of our first-ever
      capital campaign for our first-ever headquarters &mdash; to renovate a 92-year-old home
      in the Little Rock Central High School district, to provide a learning and training
      environment for creative programming and fostering community connections. We're doing
      it all in the spirit of Maya Angelou, and your support can make this possible.</p>
    <p>The Celebrate! Maya Project has been Planting Seeds and Growing Dreams in Arkansas
      since our start. We've held history immersion projects, where high school students
      interview Arkansas history makers, pen essays on their life and see their work in a
      published book. We've showcased and heard from community leaders who assist our students
      with writing, creating poetry and essays, and presenting their work to audiences. We've
      held poetry contests, art competitions, career-planning workshops and concerts that have
      enriched our community and enabled our students to develop college-ready skills.</p>
    <p>Please explore our site to learn more and pledge your support to the Planting Seeds and
      Growing Dreams campaign. Your contribution will support generations to come.&rdquo;</p>
  </div>
</section>

<section class="band band-2">
  <div class="wrap give-grid">
    <div class="rv">
      <p class="eyebrow">Ways to give</p>
      <h2 style="font-size:clamp(28px,4.2vw,46px);margin-top:12px">Every gift makes a difference.</h2>
      <p style="font-size:18px;color:var(--ink-2);margin-top:18px">Give online, by check, or
        write to us at <a href="mailto:{EMAIL}">{EMAIL}</a> &mdash; a campaign gift of any
        size, or a conversation about a larger one, starts at the same address.</p>
      <p style="font-size:17px;color:var(--ink-2);margin-top:16px">By mail: Celebrate! Maya
        Project / Capital Campaign, {ADDRESS}.</p>
    </div>
    {give_card(heading="Give to the campaign")}
  </div>
</section>
"""

# ════════════════════════════════════════════════════════════════ DONATE ═════
DONATE = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Donate</p>
    <h1>Help support the Celebrate! Maya Project</h1>
    <p class="lede">We are asking for your help in supporting our capital campaign, so we can
      build a place for the Celebrate! Maya Project to call home. With this space, we will
      increase our outreach to youth and our contributions to the community.</p>
  </div>
</section>

<section class="band-sm">
  <div class="wrap give-grid">
    <div class="rv">
      <p class="eyebrow">Your contribution</p>
      <h2 style="font-size:clamp(28px,4.2vw,44px);margin-top:12px">Will support generations to come.</h2>
      <p style="font-size:18px;color:var(--ink-2);margin-top:18px">Celebrate! Maya Project is a
        501(c)(3) non-profit organization. Individuals and companies that donate to 501(c)(3)
        public charities can deduct their gifts up to 100% of their adjusted gross income.</p>
      <p style="font-size:17px;color:var(--ink-2);margin-top:16px">EIN {EIN}</p>

      <div class="other-ways">
        <h3>Other ways to give</h3>
        <p><strong>By check.</strong> Make it out to Celebrate! Maya Project and send to
          {ADDRESS}.</p>
        <p><strong>By email.</strong> Questions about a gift, a pledge, or a sponsorship go to
          <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        <p><strong>Also available:</strong>
          <a href="{GOFUNDME}" rel="noopener">GoFundMe</a> &middot;
          <a href="{CASHAPP}" rel="noopener">Cash App</a>.</p>
      </div>
    </div>
    {give_card(heading="Make a gift")}
  </div>
</section>

<section class="band band-2">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">What it means</p>
      <h2>How your donation helps.</h2>
      <p>The Dr.&nbsp;Maya Angelou Remembrance &amp; Education Center and Outdoor Learning
        Pavilion &amp; Garden, in the Little Rock Central High School Historic District,
        will include:</p>
    </div>
    <div class="prose rv mt-l" style="max-width:none">
      <ul style="max-width:820px">
        {components()}
      </ul>
    </div>
    <p class="mt-l"><a class="btn btn-ghost" href="campaign.html">More about the campaign</a></p>
  </div>
</section>
"""

# ════════════════════════════════════════════════════════════════ EVENTS ═════
def ev(when, year, title, body, badge="past", act=""):
    b = ('<span class="badge badge-now">Upcoming</span>' if badge == "now"
         else '<span class="badge badge-past">Past</span>')
    cls = "ev rv" if badge == "now" else "ev past rv"
    return f"""<div class="{cls}">
      <div class="when">{when}<small>{year}</small></div>
      <div>{b}<h3 class="mt-s">{title}</h3><p>{body}</p></div>
      <div class="act">{act}</div></div>"""

EVENTS = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Events</p>
    <h1>Our events</h1>
    <p class="lede">Screenings, awards, poetry, concerts and conversations &mdash; across
      Arkansas, and free wherever we can make them free.</p>
  </div>
</section>

<section class="band-sm">
  <div class="wrap">
    <h2 style="font-size:clamp(24px,3.2vw,34px)">Upcoming</h2>
    <div class="mt-m">
      {ev("Fri, Oct 9", "2026",
          "<em>W.E.B. Du Bois: Rebel with a Cause</em> &mdash; screening &amp; conversation",
          "The PBS American Masters documentary, narrated by Viola Davis, screening free at the "
          "CALS Ron Robinson Theater. Director Rita Coburn then joins Netflix vice president "
          "Wade Davis in conversation. A fundraising reception at the CALS Darragh Center follows. "
          "Doors 1:30 p.m.; the program runs 2&ndash;5 p.m.",
          badge="now", act='<a class="btn btn-outline" href="dubois.html">Details</a>')}
    </div>
  </div>
</section>

<section class="band band-2">
  <div class="wrap">
    <h2 style="font-size:clamp(24px,3.2vw,34px)">Recently</h2>
    <p style="color:var(--ink-2);margin-top:12px;max-width:54ch">A record of what the Project
      has put on. These events have passed.</p>
    <div class="mt-m">
      {ev("Thu, Apr 16", "2026", "&ldquo;Still We Rise&rdquo; Spirit of Maya Awards Luncheon &amp; Celebration",
          "Held at the Great Hall, Clinton Presidential Center. Honorees: actress and comedian "
          "Phyllis Yvonne Stickney, and civil rights leader Daisy L. Gatson Bates, posthumously. "
          "Musical entertainment by the JJ Adams Jazz group.")}
      {ev("Apr 11&ndash;12", "2026", "<em>Life Doesn't Frighten Me</em>, a play",
          "A children's production adapted from Maya Angelou's 1993 poem, commissioned from "
          "St. Louis' Metro Theater Company. Saturday at UA-Pulaski Tech's Chart Theater in "
          "North Little Rock; Sunday at Lafayette County High School. Admission free.")}
      {ev("Thu, Oct 9", "2025", "Annual FriendRaiser &amp; Scholarship Drive",
          "The Project's annual gathering of friends, partners and supporters, raising funds "
          "for the scholarship program.")}
      {ev("Fri, Apr 25", "2025", "A Celebration of Southern Poetry",
          "Honoring Maya Angelou and Nikki Giovanni, with special guest actress, writer and poet "
          "Ciera Payton, and featuring local and regional southern poets, at the Ron Robinson "
          "Theater, Little Rock.")}
      {ev("Thu, Apr 24", "2025", "&ldquo;Still We Rise&rdquo; Annual Awards &amp; Luncheon",
          "Honoring awardees at the Great Hall, Clinton Presidential Center.")}
      {ev("Apr 3&ndash;4", "2025", "Book launch: <em>Maya Angelou Finds Her Voice</em>",
          "Book talks with Connie and Peter Roop and illustrator Noa Dedman, for students and "
          "educators, and at Lafayette County Elementary School.")}
    </div>
    <p class="mt-l"><a class="btn btn-ghost" href="news.html">Read the news archive</a></p>
  </div>
</section>

<section class="band">
  <div class="wrap narrow center">
    <p class="eyebrow">Stay up to date</p>
    <h2 style="font-size:clamp(26px,3.6vw,38px);margin-top:12px">Hear about the next one first.</h2>
    {signup('events')}
  </div>
</section>
"""

# ══════════════════════════════════════════════════════════════════ NEWS ═════
POSTS = [
 ("2026-03-09","Mar 2026","We're Celebrating Maya Angelou's 98th Birthday!",
  "The 2026 &ldquo;Still We Rise&rdquo; Spirit of Maya Awards Luncheon, and a commissioned "
  "children's play adapted from <em>Life Doesn't Frighten Me</em>."),
 ("2026-01-02","Jan 2026","2026 New Year Message",
  "Let's welcome the new year together. Celebrate! Maya Project is claiming 2026 as another "
  "&ldquo;Phenomenal&rdquo; year, with deep gratitude to the friends, partners and supporters "
  "who made 2025 possible."),
 ("2025-10-05","Oct 2025","FriendRaiser 2025",
  "The Project's Annual FriendRaiser &amp; Scholarship Drive. The public was warmly invited."),
 ("2025-03-24","Mar 2025","2025 &ldquo;Still We Rise&rdquo; &mdash; Celebrating Maya @ 97",
  "Southern Poetry tickets free via Eventbrite; luncheon tickets $100 each."),
 ("2024-03-10","Mar 2024","Ten Years of Growing Dreams in Arkansas Communities",
  "Celebrate! Maya Project of Arkansas marked its 10th anniversary."),
 ("2024-03-05","Mar 2024","CelebratingMaya@96: 10-Year Anniversary",
  "A month-long series &mdash; Benefit Jazz Brunch, the Spirit of Maya Awards Luncheon, and a "
  "screening of <em>Still I Rise: Maya Angelou</em>."),
 ("2023-07-13","Jul 2023","Help Build the Dr. Maya Angelou Home",
  "A campaign update from founder Janis Kearney, thanking every supporter who helped the "
  "Project get more than half way there."),
 ("2023-07-13","Jul 2023","Welcoming Advisory Board Member Tracy Chiles McGhee",
  "Janis F. Kearney announced that Washington, DC's Tracy Chiles McGhee joined the "
  "Project's advisory board."),
 ("2023-02-20","Feb 2023","Celebrating Maya @ 95",
  "Benefit concert, awards and a full ticket package for Angelou's 95th."),
 ("2022-06-25","Jun 2022","A Message from our Capital Campaign Chair, Carolyn Allen",
  "The launch of the Project's first-ever capital campaign, for its first-ever headquarters."),
 ("2022-03-23","Mar 2022","Celebrating Spring and New Beginnings, 2022",
  "A weekend of music, poetry and announcements."),
 ("2021-12-22","Dec 2021","President's 2021 Giving Season Message",
  "&ldquo;Dear Arkansas &mdash; 2021 is about to come to an end, but we don't want this year "
  "to close without saying thank you.&rdquo;"),
 ("2021-11-11","Nov 2021","Our Soil. Our Land. Our Stories.",
  "Exploring diverse careers in agriculture, with Heifer Project International and funding "
  "from the Facebook Black Community Fund / Arkansas Community Foundation."),
 ("2021-11-04","Nov 2021","Spirit of Maya Winner Stacey McAdoo",
  "The 2019 Arkansas Teacher of the Year, honoured with the Spirit of Maya Award."),
]

def news_card(date, label, title, body):
    # Ten of the fourteen posts were captured in full and have a rebuilt page.
    # The other four were only ever published as summaries, so they keep the
    # outbound link rather than a page written for them. See build/posts.py.
    href, cta = POST_URL.get(title), "Read this post"
    if not href:
        href, cta = f"{BASE}/news-page/", "Read on our news page"

    # The thumbnail comes from posts.CARD_IMAGE, which is derived from the
    # WordPress featured_media / wp_posts join in prep_post_images.py. Nothing
    # is chosen here. The four posts with no rebuilt page also have no verified
    # image, so they stay text-only rather than borrowing one -- a stand-in
    # photo on a dated article is the exact failure SITE-NOTES section 9 was
    # written to avoid.
    #
    # alt is the post page's own alt, verbatim. One image, one description: a
    # second shorter one written for the card would be a second claim about the
    # same photograph, and for the flyers it would have to drop the dates and
    # the street address, which is the only content a flyer has.
    media = ""
    art = CARD_IMAGE.get(title)
    if art:
        a, w, h, alt = art
        media = (f'<img class="card-thumb" src="assets/{a}" width="{w}"'
                 f' height="{h}" loading="lazy" decoding="async"'
                 f' alt="{_html.escape(alt)}">')
    return f"""<article class="card rv">{media}<div class="card-body">
      <p class="tag">{label}</p><h3>{title}</h3><p>{body}</p>
      <p class="more"><a class="btn btn-ghost" href="{href}">{cta}</a></p>
      </div></article>"""

NEWS = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">News</p>
    <h1>All things Celebrate! Maya Project</h1>
    <p class="lede">Announcements, campaign updates and messages from the President,
      going back to 2021.</p>
  </div>
</section>
<section class="band-sm">
  <div class="wrap">
    <h2 style="font-size:clamp(24px,3.2vw,32px)">Latest</h2>
    <div class="cards">
      {''.join(news_card(*p) for p in POSTS)}
    </div>
  </div>
</section>
<section class="band band-2">
  <div class="wrap narrow center">
    <p class="eyebrow">Stay up to date</p>
    <h2 style="font-size:clamp(26px,3.6vw,38px);margin-top:12px">Add impact to your inbox.</h2>
    {signup('news')}
  </div>
</section>
"""

# ══════════════════════════════════════════════════════════════ PARTNERS ═════
PARTNERSP = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Funders &amp; supporters</p>
    <h1>Our funders and supporters</h1>
    <p class="lede">Thank you to each of our new and longtime supporters and funders. We are
      deeply grateful for the ways you have believed in us, stood with us, and helped make
      our work possible. We hope you will stay with us as we continue expanding our work
      with youth and communities across Arkansas &mdash; and as we move toward the finish
      line in creating the Dr.&nbsp;Maya Angelou Remembrance Center.</p>
  </div>
</section>
<section class="band-sm">
  <div class="wrap">
    <p class="note rv" style="margin-bottom:22px">{len(PARTNERS) + len(SUPPORTERS)} organisations,
      foundations, schools, newsrooms, families and individuals have supported this work
      since 2014.</p>
    <h2 class="rv" style="font-size:20px;margin-bottom:14px">Organisations, foundations and schools</h2>
    <div class="partner-list rv"><ul>
      {''.join(f'<li>{p}</li>' for p in PARTNERS)}
    </ul></div>
    <h2 class="rv" style="font-size:20px;margin:48px 0 14px">Friends, funders and individual supporters</h2>
    <div class="partner-list rv"><ul>
      {''.join(f'<li>{p}</li>' for p in SUPPORTERS)}
    </ul></div>
  </div>
</section>
<section class="band band-2">
  <div class="wrap narrow center">
    <h2 style="font-size:clamp(26px,3.6vw,38px)">Become a partner.</h2>
    <p style="color:var(--ink-2);margin-top:16px">Sponsor a scholarship, host a Celebrate! Maya
      conversation in your community, or support the poetry contest.</p>
    <p class="mt-m"><a class="btn btn-primary" href="contact.html#involved">Get in touch</a></p>
  </div>
</section>
"""

# ════════════════════════════════════════════════════════════════ PHOTOS ═════
PHOTOSET = [
 ("students.jpg","A Celebrate! Maya Project youth writing project.",
  "Students writing at a table alongside an older volunteer during a youth writing project."),
 ("luncheon.jpg","Guests at a Celebrate! Maya Project luncheon.",
  "Guests seated together at purple-clothed tables during a luncheon."),
 ("award.jpg","A Spirit of Maya Award presentation.",
  "Two women standing together, one holding an engraved award plaque."),
 ("banner.jpg","Supporters sign the Growing Dreams banner.",
  "Several people leaning over a long printed banner to sign it."),
 ("archive.jpg","Students examine the archive.",
  "Young people looking into a display case of documents with a guide."),
 ("book.jpg","A book talk in progress.",
  "Two women at a table, one holding an illustrated children's book."),
 ("remembrance.jpg","The planning committee for the first Day of Remembrance, Stamps, Arkansas.",
  "The planning committee for the first Day of Remembrance, photographed outdoors in Stamps, Arkansas."),
 ("friendraiser.jpg","The first annual CMP FriendRaiser, 2015.",
  "Guests gathered on the steps and porch of a house for the first annual FriendRaiser in 2015."),
 ("writing.jpg","The Chicot County youth writing project.",
  "Students writing at a table with an older participant during the Chicot County youth writing project."),
 ("scholars.jpg","Poetry award winners with Elliott Jones.",
  "Celebrate! Maya Project poetry award winners seated together with Elliott Jones in a school gymnasium."),
 ("play.jpg","<em>Life Doesn't Frighten Me</em>, 2026.",
  "Poster for the play Life Doesn't Frighten Me, adapted from Maya Angelou's poem."),
 ("janis.jpg","Janis F. Kearney, founder and president.",
  "A studio portrait of Janis F. Kearney, founder and president of the Celebrate! Maya Project."),
 # ── supplied by Janis, 2026-09-18. Every caption below is her own filename and
 # nothing added to it; where she named a person, she named them.
 ("jp-retreat.jpg","Students and staff at the Poetry and Prose Retreat.",
  "A large group of students and staff in matching Celebrate! Maya Project shirts, seated together outdoors."),
 ("jp-retreat-2023.jpg","The 2023 Poetry and Prose Retreat.",
  "Students and staff gathered inside a lodge at the 2023 Celebrate! Maya Project Poetry and Prose Retreat."),
 ("jp-retreat-room.jpg","The Poetry and Prose Retreat.",
  "Participants in Celebrate! Maya Project shirts standing together in a meeting room at the Poetry and Prose Retreat."),
 ("jp-church.jpg","Maya Angelou's childhood church, Stamps, Arkansas.",
  "A group standing outside a white clapboard church with red doors &mdash; Maya Angelou's childhood church in Stamps, Arkansas."),
 ("jp-play.jpg","<em>Life Doesn't Frighten Me</em>.",
  "Four people together in front of a Celebrate! Maya Project backdrop at the Life Doesn't Frighten Me play."),
 ("jp-artist.jpg","Living artist Joelle Storet.",
  "The artist Joelle Storet painting at an easel, palette in hand."),
 ("jp-arts-schools.jpg","The Arts in the Schools project.",
  "An adult and a young student standing together with the student's artwork during the Arts in the Schools project."),
 ("jp-workshop.jpg","A Youth Writing and History Workshop.",
  "Students gathered around a table during a Celebrate! Maya Project Youth Writing and History Workshop."),
 ("jp-chicot.jpg","The Chicot County Writing History Project.",
  "Two young participants standing with an older woman at the Chicot County Writing History Project."),
 ("jp-mayor-elliott.jpg","Mayor Bright, Elliott Jones and Janis F. Kearney.",
  "Stamps Mayor David Bright, Elliott Jones &mdash; grandson of Maya Angelou &mdash; and Janis F. Kearney together in a school gymnasium."),
 ("jp-elliott-janis.jpg","Elliott Jones and Janis F. Kearney.",
  "Elliott Jones and Janis F. Kearney standing together outdoors beside a lake."),
 ("jp-elliott-mayor.jpg","Elliott Jones and the Mayor.",
  "Elliott Jones and the Mayor photographed from behind, arms around each other, looking out over a lake."),
 ("jp-mayor-bright.jpg","Stamps Mayor David Bright.",
  "Stamps Mayor David Bright speaking at a podium, with Janis F. Kearney seated at the back right."),
]
PHOTOS = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Our photos</p>
    <h1>The work, as it happens</h1>
    <p class="lede">Workshops, luncheons, awards and the people who show up for them.</p>
  </div>
</section>
<section class="band-sm">
  <div class="wrap">
    <div class="photos">
      {''.join(f'<figure class="rv"><img src="assets/{f}" loading="lazy" alt="{alt}">'
               f'<figcaption>{cap}</figcaption></figure>' for f, cap, alt in PHOTOSET)}
    </div>
    <p class="mt-l"><a class="btn btn-ghost" href="https://www.facebook.com/celebratemaya/" rel="noopener">More on Facebook</a></p>
  </div>
</section>
"""

# ═══════════════════════════════════════════════════════════════ CONTACT ═════
CONTACT = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Get in touch</h1>
    <p class="lede">Questions about an event, a partnership, a scholarship, or the capital
      campaign &mdash; we read everything.</p>
  </div>
</section>

<section class="band-sm">
  <div class="wrap">
    <h2 style="font-size:clamp(24px,3.2vw,32px)">How to reach us</h2>
    <div class="contact-grid">
      <div class="rv">
        <h3>Email</h3>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>
           General enquiries and event questions.</p>
      </div>
      <div class="rv">
        <h3>Mail</h3>
        <p>Celebrate! Maya Project<br>PO Box 241792<br>Little Rock, AR 72223</p>
      </div>
      <div class="rv">
        <h3>Follow</h3>
        <p>We post events and programme news on
           <a href="https://www.facebook.com/celebratemaya/" rel="noopener">Facebook</a>,
           <a href="https://www.instagram.com/celebratemayaproject/" rel="noopener">Instagram</a>,
           <a href="https://twitter.com/celebratemaya" rel="noopener">X</a> and
           <a href="https://www.linkedin.com/company/celebrate-maya" rel="noopener">LinkedIn</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="band band-2" id="involved">
  <div class="wrap">
    <div class="band-head rv">
      <p class="eyebrow">Get involved</p>
      <h2>Join our circle of friends.</h2>
      <p>Become a volunteer or a partner, sponsor a scholarship, support the poetry contest,
         or host a Celebrate! Maya conversation in your own community.</p>
    </div>
    <div class="cards two">
      <article class="card rv">
        <img src="assets/volunteer.jpg" width="900" height="675" loading="lazy"
          alt="Celebrate! Maya Project volunteers seated together at a table during a community programme.">
        <div class="card-body">
        <p class="tag">Volunteer</p>
        <h3>Give your time</h3>
        <p>We work with parents, educators, community leaders and other nonprofits across
           Arkansas, with a particular focus on the Delta. Tell us what you'd like to do and
           where you are, and we'll find the fit.</p>
        <p class="more"><a class="btn btn-primary" href="mailto:{EMAIL}?subject=Volunteering%20with%20Celebrate!%20Maya%20Project">Email us about volunteering</a></p>
      </div></article>
      <article class="card rv"><div class="card-body">
        <p class="tag">Partner</p>
        <h3>Bring Maya to your community</h3>
        <p>Schools, libraries, churches and civic organisations have hosted our workshops,
           forums and screenings. If you have a room and an audience, we can bring the rest.</p>
        <p class="more"><a class="btn btn-primary" href="mailto:{EMAIL}?subject=Partnering%20with%20Celebrate!%20Maya%20Project">Email us about partnering</a></p>
      </div></article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap narrow center">
    <p class="eyebrow">Stay up to date</p>
    <h2 style="font-size:clamp(26px,3.6vw,38px);margin-top:12px">Add impact to your inbox.</h2>
    {signup('contact')}
  </div>
</section>
"""

# ═══════════════════════════════════════════════════════════════ PRIVACY ═════
PRIVACY = f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Privacy</p>
    <h1>How we handle your information</h1>
    <p class="lede">In plain language: we collect very little, we don't sell any of it, and
      you can ask us to delete it.</p>
  </div>
</section>
<section class="band-sm">
  <div class="wrap prose rv">
    <h2>What we collect</h2>
    <p>If you subscribe to our newsletter, we collect your email address. If you make a
      donation, the payment is handled by our payment providers &mdash; we receive your name,
      the amount, and the contact details you choose to share, so we can thank you and issue
      an acknowledgement for tax purposes. If you email or call us, we keep that
      correspondence.</p>
    <p>We do not ask for, and you should never send us, government identification, a copy of
      a photo ID, or payment card numbers by email.</p>

    <h2>Payment processing</h2>
    <p>Donations are processed by third-party providers, each with its own privacy policy.
      Card details are entered on the provider's own systems and are never stored by the
      Celebrate! Maya Project.</p>

    <h2>What we do with it</h2>
    <p>We use your information to send you news you asked for, to acknowledge gifts, and to
      answer your questions. We do not sell, rent or trade your personal information.</p>

    <h2>Unsubscribing and deletion</h2>
    <p>Every newsletter has an unsubscribe link. You can also email
      <a href="mailto:{EMAIL}">{EMAIL}</a> at any time and ask us to remove you from our
      lists or delete the information we hold about you.</p>

    <h2>Other sites</h2>
    <p>Our pages link to other organisations &mdash; ticketing, payment and social platforms.
      We are not responsible for what those sites collect. Please read their policies.</p>

    <h2>Questions or complaints</h2>
    <p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a>, or to Celebrate! Maya Project,
      {ADDRESS}. We will respond as quickly as we can.</p>

    <p class="note" style="margin-top:40px">This page replaces the previous &ldquo;Terms of
      site&rdquo; page, which was unedited sample text supplied with the website template and
      did not describe this organisation. It should be reviewed by the Project's counsel
      before it is treated as a legal notice.</p>
  </div>
</section>
"""

# ══════════════════════════════════════════════════════════════════ BUILD ════
PAGES = [
  ("index.html","Celebrate! Maya Project — Growing dreams in Arkansas since 2014",
   "The Celebrate! Maya Project promotes the life and legacy of Dr. Maya Angelou through literacy and humanities work with the children and communities of Arkansas. Next: a free W.E.B. Du Bois screening, October 9 in Little Rock.", HOME, ""),
  ("dubois.html","W.E.B. Du Bois: Rebel with a Cause — Free Screening, October 9 | Celebrate! Maya Project",
   "A free screening of the PBS American Masters documentary, followed by a live conversation with director Rita Coburn and Netflix vice president Wade Davis. Friday, October 9, 2026, CALS Ron Robinson Theater, Little Rock.", DUBOIS, DUBOIS_SCHEMA),
  ("events.html","Events | Celebrate! Maya Project",
   "Screenings, awards, poetry and community conversations across Arkansas. Next: W.E.B. Du Bois: Rebel with a Cause, free, October 9 in Little Rock.", EVENTS, ""),
  ("about.html","About Us | Celebrate! Maya Project",
   "Founded in Stamps, Arkansas in 2014 to promote the life, contributions and history of Dr. Maya Angelou. Our story, our boards, and our founder Janis F. Kearney.", ABOUT, ""),
  ("campaign.html","Our Capital Campaign | Celebrate! Maya Project",
   "Planting Seeds and Growing Dreams: building the Dr. Maya Angelou Remembrance & Education Center and Outdoor Learning Pavilion & Garden in the Little Rock Central High School Historic District, to open by April 2028.", CAMPAIGN, ""),
  ("donate.html","Donate | Celebrate! Maya Project",
   "Support literacy and humanities programming for Arkansas youth. Celebrate! Maya Project is a 501(c)(3) nonprofit; gifts are tax-deductible.", DONATE, ""),
  ("news.html","News | Celebrate! Maya Project",
   "Announcements, campaign updates and messages from the President of the Celebrate! Maya Project.", NEWS, ""),
  ("partners.html","Funders & Supporters | Celebrate! Maya Project",
   "Thank you to each of our new and longtime supporters and funders — the organisations, foundations, schools, families and individuals who have supported the Celebrate! Maya Project since 2014.", PARTNERSP, ""),
  ("photos.html","Photos | Celebrate! Maya Project",
   "Workshops, luncheons, awards and the people who show up for them.", PHOTOS, ""),
  ("contact.html","Contact | Celebrate! Maya Project",
   "Reach the Celebrate! Maya Project about events, partnerships, scholarships or the capital campaign — or find out how to get involved.", CONTACT, ""),
  ("privacy.html","Privacy | Celebrate! Maya Project",
   "How the Celebrate! Maya Project collects, uses and stores your information.", PRIVACY, ""),
]

if __name__ == "__main__":
    # Hero images first: posts.py renders <img> tags that must point at files
    # that already exist on disk, and this is the step that puts them there.
    print("  post hero images")
    prep_post_images.build()
    print()
    print("  revision-pass photos (Janis, 2026-09-17)")
    prep_update_images.main()
    print()
    # Runs AFTER prep_update_images on purpose: where Janis's own photograph
    # answers a note better than the library pick, hers overwrites it.
    print("  photos supplied by Janis (2026-09-18)")
    prep_janis_photos.main()
    print()

    total = 0
    for slug, title, desc, body, extra in PAGES:
        html = layout(slug, title, desc, body, extra_head=extra)
        p = os.path.join(SITE, slug)
        open(p, "w", encoding="utf-8").write(html)
        total += os.path.getsize(p)
        print(f"  {slug:16s} {os.path.getsize(p)/1024:>6.1f} KB")
    print()
    posts.build()
    total += sum(os.path.getsize(os.path.join(SITE, o)) for o in POST_URL.values())
    assets = os.path.join(SITE, "assets")
    akb = sum(os.path.getsize(os.path.join(assets, f)) for f in os.listdir(assets)) / 1024
    print(f"\n  {len(PAGES) + len(POST_URL)} pages   {total/1024:.0f} KB of HTML")
    print(f"  assets    {akb:.0f} KB across {len(os.listdir(assets))} files")
    print(f"  ONE stylesheet, ONE script. The live site loads 43 stylesheets and 70 scripts.")
