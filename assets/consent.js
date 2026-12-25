(function () {
  "use strict";

  var GA_ID = "G-BRN5N11G4Y";
  var STORAGE_KEY = "rmr_cookie_consent_v1";
  var consent = null;
  var analyticsLoaded = false;

  var copy = {
    uk: {
      title: "Налаштування cookies",
      body: "Ми використовуємо Google Analytics лише для статистики відвідувань і тільки після вашої згоди. Аналітичні cookies необов’язкові.",
      accept: "Дозволити аналітику",
      reject: "Відхилити",
      settings: "Налаштування cookies",
      details: "Докладніше про cookies",
      saved: "Налаштування збережено."
    },
    ru: {
      title: "Настройки cookies",
      body: "Мы используем Google Analytics только для статистики посещений и только с вашего согласия. Аналитические cookies необязательны.",
      accept: "Разрешить аналитику",
      reject: "Отклонить",
      settings: "Настройки cookies",
      details: "Подробнее о cookies",
      saved: "Настройки сохранены."
    },
    en: {
      title: "Cookie preferences",
      body: "We use Google Analytics for visitor statistics only after you give consent. Analytics cookies are optional.",
      accept: "Allow analytics",
      reject: "Reject optional",
      settings: "Cookie settings",
      details: "Cookie information",
      saved: "Your preferences have been saved."
    },
    de: {
      title: "Cookie-Einstellungen",
      body: "Google Analytics wird nur mit Ihrer Zustimmung zur Besucherstatistik verwendet. Analyse-Cookies sind optional.",
      accept: "Analyse erlauben",
      reject: "Ablehnen",
      settings: "Cookie-Einstellungen",
      details: "Cookie-Informationen",
      saved: "Einstellungen gespeichert."
    },
    fr: {
      title: "Préférences de cookies",
      body: "Google Analytics est utilisé pour les statistiques de visite uniquement avec votre consentement. Les cookies analytiques sont facultatifs.",
      accept: "Autoriser l’analyse",
      reject: "Refuser",
      settings: "Paramètres des cookies",
      details: "Informations sur les cookies",
      saved: "Préférences enregistrées."
    }
  };

  function language() {
    var lang = (document.documentElement.lang || "en").toLowerCase().slice(0, 2);
    return copy[lang] ? lang : "en";
  }

  function readConsent() {
    try {
      var value = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || "null");
      if (value && typeof value.analytics === "boolean") return value;
    } catch (error) {}
    return null;
  }

  function gtagConsent(analyticsAllowed) {
    if (typeof window.gtag !== "function") return;
    window.gtag("consent", "update", {
      analytics_storage: analyticsAllowed ? "granted" : "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
  }

  // Remember the owner's browser as internal even before analytics consent.
  try {
    var internalFlag = new URLSearchParams(window.location.search).get("internal");
    if (internalFlag === "1") localStorage.setItem("rmr_internal", "1");
    if (internalFlag === "0") localStorage.removeItem("rmr_internal");
  } catch (e) {}

  function loadAnalytics() {
    if (analyticsLoaded) {
      gtagConsent(true);
      return;
    }
    analyticsLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };

    window.gtag("consent", "default", {
      analytics_storage: "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
    window.gtag("consent", "update", {
      analytics_storage: "granted",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
    window.gtag("js", new Date());
    // Owner's own visits: open any page once with ?internal=1 to mark this
    // browser as internal (?internal=0 to undo). GA4's "Internal Traffic"
    // data filter then excludes these sessions from reports.
    var internal = false;
    try { internal = localStorage.getItem("rmr_internal") === "1"; } catch (e) {}
    var gaConfig = { anonymize_ip: true };
    if (internal) gaConfig.traffic_type = "internal";
    window.gtag("config", GA_ID, gaConfig);

    var script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA_ID);
    script.onerror = function () {
      analyticsLoaded = false;
    };
    document.head.appendChild(script);
  }

  function removeAnalyticsCookies() {
    var names = document.cookie ? document.cookie.split(";") : [];
    names.forEach(function (item) {
      var name = item.trim().split("=")[0];
      if (/^_ga(?:_|$)|^_gid$|^_gat(?:_|$)/.test(name)) {
        document.cookie = name + "=; Max-Age=0; path=/; SameSite=Lax";
        document.cookie = name + "=; Max-Age=0; path=/; domain=" + location.hostname + "; SameSite=Lax";
      }
    });
  }

  function saveChoice(allowed) {
    consent = { analytics: !!allowed, updatedAt: new Date().toISOString() };
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(consent));
    } catch (error) {}

    if (allowed) {
      loadAnalytics();
    } else {
      gtagConsent(false);
      removeAnalyticsCookies();
    }
    render();
  }

  function element(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function render() {
    var strings = copy[language()];
    var existing = document.getElementById("rmr-cookie-banner");
    if (existing) existing.remove();

    var settings = document.getElementById("rmr-cookie-settings");
    if (settings) settings.remove();

    if (!consent) {
      var banner = element("section", "rmr-cookie-banner");
      banner.id = "rmr-cookie-banner";
      banner.setAttribute("role", "region");
      banner.setAttribute("aria-label", strings.title);

      var heading = element("h2", "rmr-cookie-title", strings.title);
      var message = element("p", "rmr-cookie-text", strings.body);
      var details = element("a", "rmr-cookie-details", strings.details);
      details.href = "/cookie-notice.html?lang=" + encodeURIComponent(language());

      var actions = element("div", "rmr-cookie-actions");
      var reject = element("button", "rmr-cookie-button rmr-cookie-reject", strings.reject);
      reject.type = "button";
      reject.addEventListener("click", function () { saveChoice(false); });

      var accept = element("button", "rmr-cookie-button rmr-cookie-accept", strings.accept);
      accept.type = "button";
      accept.addEventListener("click", function () { saveChoice(true); });

      actions.appendChild(reject);
      actions.appendChild(accept);
      banner.appendChild(heading);
      banner.appendChild(message);
      banner.appendChild(details);
      banner.appendChild(actions);
      document.body.appendChild(banner);

      var firstButton = banner.querySelector("button");
      if (firstButton) firstButton.setAttribute("aria-label", strings.reject);
      return;
    }

    var footerSlot = document.querySelector("footer .footer-inner") || document.querySelector("footer .wrap") || document.querySelector("footer");
    var settingsButton = element("button", footerSlot ? "rmr-cookie-settings-link" : "rmr-cookie-settings", strings.settings);
    settingsButton.id = "rmr-cookie-settings";
    settingsButton.type = "button";
    settingsButton.addEventListener("click", function () {
      consent = null;
      render();
      var reject = document.querySelector(".rmr-cookie-reject");
      if (reject) reject.focus();
    });
    (footerSlot || document.body).appendChild(settingsButton);
  }

  function injectStyles() {
    if (document.getElementById("rmr-cookie-styles")) return;
    var style = document.createElement("style");
    style.id = "rmr-cookie-styles";
    style.textContent = [
      ".rmr-cookie-banner{position:fixed;z-index:2147483000;left:20px;right:20px;bottom:20px;max-width:760px;margin:0 auto;padding:20px 22px;background:#101010;color:#f7f7f7;border:1px solid #444;border-radius:14px;box-shadow:0 12px 42px rgba(0,0,0,.42);font:14px/1.5 system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}",
      ".rmr-cookie-title{margin:0 0 7px;font-size:17px;line-height:1.3;font-weight:700;color:inherit}",
      ".rmr-cookie-text{margin:0 0 8px;color:#ddd}",
      ".rmr-cookie-details{display:inline-block;margin:0 0 14px;color:#c8c8c8;text-decoration:underline;text-underline-offset:3px}",
      ".rmr-cookie-actions{display:flex;flex-wrap:wrap;gap:9px;justify-content:flex-end}",
      ".rmr-cookie-button,.rmr-cookie-settings{font:600 13px/1.2 system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;cursor:pointer;border-radius:8px;padding:11px 15px}",
      ".rmr-cookie-reject{background:transparent;color:#fff;border:1px solid #777}",
      ".rmr-cookie-accept{background:#f5f5f5;color:#111;border:1px solid #f5f5f5}",
      ".rmr-cookie-settings{position:fixed;z-index:2147482999;left:14px;bottom:14px;background:#111;color:#fff;border:1px solid #666;padding:9px 12px;box-shadow:0 3px 16px rgba(0,0,0,.25)}",
      ".rmr-cookie-button:focus-visible,.rmr-cookie-settings:focus-visible,.rmr-cookie-details:focus-visible{outline:3px solid #aaa;outline-offset:3px}",
      "@media(max-width:540px){.rmr-cookie-banner{left:10px;right:10px;bottom:10px;padding:16px}.rmr-cookie-actions{justify-content:stretch}.rmr-cookie-button{flex:1;min-width:120px}.rmr-cookie-settings{left:8px;bottom:8px}}"
    ].join("");
    document.head.appendChild(style);
  }

  function init() {
    consent = readConsent();
    if (consent && consent.analytics) loadAnalytics();
    injectStyles();
    render();
  }

  window.RMRConsent = {
    open: function () {
      consent = null;
      render();
    },
    getChoice: function () {
      return consent ? consent.analytics : null;
    }
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
