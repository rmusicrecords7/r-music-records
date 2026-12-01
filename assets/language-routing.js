/*
 * Locale routing is intentionally disabled.
 *
 * Each language has its own indexable URL and the language selector uses
 * ordinary links. Do not redirect the canonical Ukrainian homepage based on
 * browser language or IP geolocation: automated crawlers can otherwise see
 * the root URL as a redirect and select the wrong canonical page.
 */
(function () {
  "use strict";
  // Language navigation is handled by explicit <a href> links in each page.
})();
