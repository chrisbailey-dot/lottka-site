/* Ad measurement for lottka.com: Google tag + LinkedIn Insight Tag, behind a consent banner.
   Nothing loads and no banner shows until the IDs below are filled in.
   Until a visitor accepts, Google runs in consent mode with ad and analytics storage denied
   (no cookies) and LinkedIn is not loaded at all. */
(function () {
  var CONFIG = {
    googleTagId: "",          // e.g. "G-XXXXXXXXXX" (Analytics) or "AW-XXXXXXXXX" (Google Ads)
    googleAdsDemoSendTo: "",  // e.g. "AW-XXXXXXXXX/AbCdEfGhIj" (Google Ads conversion for Book a demo)
    linkedInPartnerId: "",    // e.g. "1234567"
    linkedInDemoConversionId: "" // e.g. "12345678" (LinkedIn conversion for Book a demo)
  };
  if (!CONFIG.googleTagId && !CONFIG.linkedInPartnerId) return;

  var KEY = "lottka-consent";
  var pl = (document.documentElement.lang || "").toLowerCase().indexOf("pl") === 0;
  var T = pl ? {
    text: "Używamy plików cookie Google i LinkedIn, żeby sprawdzać, które reklamy prowadzą do umówienia prezentacji. Możesz je przyjąć lub odrzucić.",
    accept: "Akceptuję", reject: "Odrzucam", more: "Więcej", settings: "Ustawienia cookie"
  } : {
    text: "We use Google and LinkedIn cookies to see which of our ads lead to a booked demo. You can accept or reject them.",
    accept: "Accept", reject: "Reject", more: "More", settings: "Cookie settings"
  };

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function store(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;

  if (CONFIG.googleTagId) {
    gtag("consent", "default", {
      ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied",
      analytics_storage: "denied", wait_for_update: 500
    });
    var g = document.createElement("script");
    g.async = true;
    g.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CONFIG.googleTagId);
    document.head.appendChild(g);
    gtag("js", new Date());
    gtag("config", CONFIG.googleTagId);
  }

  var liLoaded = false;
  function loadLinkedIn() {
    if (liLoaded || !CONFIG.linkedInPartnerId) return;
    liLoaded = true;
    window._linkedin_partner_id = CONFIG.linkedInPartnerId;
    window._linkedin_data_partner_ids = window._linkedin_data_partner_ids || [];
    window._linkedin_data_partner_ids.push(CONFIG.linkedInPartnerId);
    if (!window.lintrk) {
      window.lintrk = function (a, b) { window.lintrk.q.push([a, b]); };
      window.lintrk.q = [];
    }
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://snap.licdn.com/li.lms-analytics/insight.min.js";
    document.head.appendChild(s);
  }

  function apply(choice) {
    var on = choice === "granted";
    if (CONFIG.googleTagId) {
      gtag("consent", "update", {
        ad_storage: on ? "granted" : "denied", ad_user_data: on ? "granted" : "denied",
        ad_personalization: on ? "granted" : "denied", analytics_storage: on ? "granted" : "denied"
      });
    }
    if (on) loadLinkedIn();
  }

  // Count every Book a demo click (the booking itself happens on Google Calendar's own page).
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="calendar.app.google"]');
    if (!a) return;
    if (CONFIG.googleTagId) {
      gtag("event", "book_demo_click", { link_url: a.href, page_path: location.pathname });
      if (CONFIG.googleAdsDemoSendTo) gtag("event", "conversion", { send_to: CONFIG.googleAdsDemoSendTo });
    }
    if (liLoaded && CONFIG.linkedInDemoConversionId && window.lintrk) {
      window.lintrk("track", { conversion_id: Number(CONFIG.linkedInDemoConversionId) });
    }
  }, true);

  var banner;
  function showBanner() {
    if (banner) { banner.style.display = "flex"; return; }
    var css = document.createElement("style");
    css.textContent =
      "#lk-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:620px;margin:0 auto;" +
      "display:flex;gap:14px;align-items:center;flex-wrap:wrap;background:#13202e;color:#fff;border-radius:14px;" +
      "padding:14px 16px;box-shadow:0 16px 40px -16px rgba(19,32,46,.6);font:15px/1.45 Inter,system-ui,sans-serif}" +
      "#lk-consent p{margin:0;flex:1 1 280px}#lk-consent a{color:#f2b179}" +
      "#lk-consent button{border:0;border-radius:10px;padding:9px 16px;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}" +
      "#lk-consent .ok{background:#e8742c;color:#fff}#lk-consent .no{background:#2a3a4b;color:#fff}";
    document.head.appendChild(css);
    banner = document.createElement("div");
    banner.id = "lk-consent";
    banner.setAttribute("role", "dialog");
    banner.setAttribute("aria-label", T.settings);
    banner.innerHTML = '<p>' + T.text + ' <a href="/legal/">' + T.more + '</a></p>' +
      '<button type="button" class="no">' + T.reject + '</button>' +
      '<button type="button" class="ok">' + T.accept + '</button>';
    banner.querySelector(".ok").onclick = function () { store("granted"); apply("granted"); banner.style.display = "none"; };
    banner.querySelector(".no").onclick = function () {
      var was = stored();
      store("denied"); apply("denied"); banner.style.display = "none";
      if (was === "granted") location.reload(); // drop LinkedIn's script if it was already running
    };
    document.body.appendChild(banner);
  }

  function addSettingsLink() {
    var nav = document.querySelector("footer nav.legal") || document.querySelector("footer");
    if (!nav) return;
    var a = document.createElement("a");
    a.href = "#";
    a.textContent = T.settings;
    a.onclick = function (e) { e.preventDefault(); showBanner(); };
    nav.appendChild(a);
  }

  var choice = stored();
  if (choice) apply(choice);
  function ready() { addSettingsLink(); if (!choice) showBanner(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready); else ready();
})();
