/* Celebrate! Maya Project — site behaviour.
   One file, no framework, no jQuery. Everything degrades: with JS off the nav is
   a plain row of links, nothing is hidden, and every page still reads. */
(function () {
  "use strict";

  document.documentElement.className += " js";

  var reduced = window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var yr = document.getElementById("yr");
  if (yr) { yr.textContent = new Date().getFullYear(); }

  /* ── Mobile nav ──────────────────────────────────────────────────────────
     A real disclosure, not a CSS checkbox hack: it reports state to assistive
     tech, closes on Escape, and returns focus to the button. */
  var toggle = document.getElementById("navToggle");
  var links = document.getElementById("navLinks");
  if (toggle && links) {
    var mq = window.matchMedia("(max-width: 1000px)");
    var sync = function () {
      if (mq.matches) {
        links.hidden = toggle.getAttribute("aria-expanded") !== "true";
      } else {
        links.hidden = false;
        toggle.setAttribute("aria-expanded", "false");
      }
    };
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      sync();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        toggle.setAttribute("aria-expanded", "false");
        sync();
        toggle.focus();
      }
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A" && mq.matches) {
        toggle.setAttribute("aria-expanded", "false");
        sync();
      }
    });
    (mq.addEventListener ? mq.addEventListener.bind(mq, "change")
                         : mq.addListener.bind(mq))(sync);
    sync();
  }

  /* ── Reveal on scroll ─────────────────────────────────────────────────── */
  var rv = [].slice.call(document.querySelectorAll(".rv"));
  var revealAll = function () { rv.forEach(function (el) { el.classList.add("in"); }); };
  if (rv.length) {
    if (reduced || !("IntersectionObserver" in window)) {
      revealAll();
    } else {
      document.documentElement.className += " anim";
      setTimeout(revealAll, 2500);              // failsafe: never stay hidden
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          var sibs = [].slice.call(e.target.parentNode.children).filter(function (n) {
            return n.classList && n.classList.contains("rv");
          });
          e.target.style.transitionDelay = Math.min(sibs.indexOf(e.target), 3) * 85 + "ms";
          e.target.classList.add("in");
          io.unobserve(e.target);
        });
      }, { rootMargin: "0px 0px -12% 0px", threshold: 0.08 });
      rv.forEach(function (el) { io.observe(el); });
    }
  }

  /* ── Damped scroll-progress parallax on the hero objects ──────────────── */
  var objs = [].slice.call(document.querySelectorAll("[data-parallax]"))
    .map(function (el) { return { el: el, amt: parseFloat(el.getAttribute("data-parallax")) || -26, cur: 0, tgt: 0 }; });
  if (!reduced && objs.length) {
    var running = false;
    var measure = function () {
      var vh = window.innerHeight;
      objs.forEach(function (o) {
        var r = o.el.getBoundingClientRect();
        o.tgt = Math.max(-1, Math.min(1, (vh / 2 - (r.top + r.height / 2)) / vh));
      });
    };
    var tick = function () {
      var moving = false;
      objs.forEach(function (o) {
        o.cur += (o.tgt - o.cur) * 0.085;
        o.el.style.transform = "translate3d(0," + (o.cur * o.amt).toFixed(2) + "px,0)";
        if (Math.abs(o.tgt - o.cur) > 0.0004) moving = true;
      });
      if (moving) { requestAnimationFrame(tick); } else { running = false; }
    };
    var kick = function () { measure(); if (!running) { running = true; requestAnimationFrame(tick); } };
    kick();
    window.addEventListener("scroll", kick, { passive: true });
    window.addEventListener("resize", kick, { passive: true });
  }

  /* ── Days until the screening. Expires itself correctly. ──────────────── */
  var u = document.getElementById("urgency");
  if (u) {
    var END = new Date("2026-10-09T17:00:00-05:00");
    // Calendar days, not elapsed ms: dividing raw ms says "24 days" on a day a
    // person would call 23, because the remainder carries the time of day.
    var d0 = new Date(); d0.setHours(0, 0, 0, 0);
    var d1 = new Date(2026, 9, 9); d1.setHours(0, 0, 0, 0);
    var days = Math.round((d1 - d0) / 86400000);
    var msg = "";
    if (new Date() > END)   { msg = "This screening has passed. Thank you to everyone who came."; }
    else if (days <= 0)     { msg = "Today. Doors at 1:30 p.m."; }
    else if (days === 1)    { msg = "Tomorrow. Doors at 1:30 p.m."; }
    else if (days <= 60)    { msg = days + " days away · 315 seats · free registration"; }
    if (msg) { u.textContent = msg; u.hidden = false; }
  }

  /* ── Gift amount selector ─────────────────────────────────────────────── */
  var give = document.getElementById("giveBtn");
  if (give) {
    var GIVEBUTTER = give.getAttribute("data-givebutter") || "";
    var MIN = parseInt(give.getAttribute("data-min"), 10) || 0;
    var SUFFIX = give.getAttribute("data-suffix") || "";
    var btns = [].slice.call(document.querySelectorAll(".amt"));
    var custom = document.getElementById("custom");
    var input = document.getElementById("customAmt");

    var linkFor = function (amount) {
      if (!GIVEBUTTER || GIVEBUTTER.indexOf("YOUR-CAMPAIGN") > -1) return GIVEBUTTER;
      return GIVEBUTTER + (GIVEBUTTER.indexOf("?") > -1 ? "&" : "?") + "amount=" + amount;
    };
    var render = function () {
      var sel = btns.filter(function (b) { return b.getAttribute("aria-pressed") === "true"; })[0];
      var isOther = sel && sel.getAttribute("data-amt") === "other";
      if (custom) custom.classList.toggle("on", !!isOther);
      // MIN is 0 on general giving, where there is no minimum -- but "Give $0"
      // is still not a button anyone should be able to produce, so the floor is 1.
      var floor = MIN || 1;
      var amount = isOther
        ? Math.max(floor, parseInt(input.value, 10) || floor)
        : parseInt(sel ? sel.getAttribute("data-amt") : floor, 10);
      give.textContent = "Give $" + amount.toLocaleString() + (MIN && amount >= MIN ? SUFFIX : "");
      give.href = linkFor(amount);
    };
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
        render();
        if (b.getAttribute("data-amt") === "other" && input) input.focus();
      });
    });
    if (input) {
      input.addEventListener("input", render);
      input.addEventListener("blur", function () {
        if ((parseInt(input.value, 10) || 0) < (MIN || 1)) { input.value = MIN || 1; render(); }
      });
    }
    render();
  }
})();
