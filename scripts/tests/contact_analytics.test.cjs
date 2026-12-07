"use strict";
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const vm = require("node:vm");
const source = readFileSync(require("node:path").resolve(__dirname, "../../templates/material-ledger.js"), "utf8");

function harness(analytics = "present") {
  const events = [], listeners = {};
  const document = {
    baseURI: "https://jadewavesenterprise.com/", title: "Private title",
    querySelector(selector) { return selector === 'link[rel="canonical"]' ? {getAttribute: () => "https://jadewavesenterprise.com/products/hdpe-pipes/"} : null; },
    querySelectorAll() { return []; }, getElementById() { return null; },
    addEventListener(type, callback) { listeners[type] = callback; },
    documentElement: {classList: {remove() {}}}, body: {classList: {add() {}}},
  };
  const location = {origin: "https://jadewavesenterprise.com", pathname: "/products/hdpe-pipes/", href: "https://jadewavesenterprise.com/products/hdpe-pipes/?email=private@example.test#private"};
  const window = {location, matchMedia: () => ({matches:true, addEventListener() {}})};
  if (analytics !== "absent") window.gtag = (...args) => { if (analytics === "throws") throw Error("Blocked"); events.push(args); };
  vm.runInNewContext(source, {window, document, location, URL, sessionStorage: {getItem() {return null;}}});
  return {events, click(href, extra = {}) {
    const link = {getAttribute: () => href};
    listeners.click({target: {closest: () => link}, button:0, defaultPrevented:false, ...extra});
  }};
}

for (const [method, href] of [
  ["whatsapp", "https://wa.me/919998835503?text=Private%20buyer%20message"],
  ["email", "mailto:deep@jadewavesenterprise.com?subject=Private&body=private@example.test"],
  ["phone", "tel:+91%2099988%2035503".replace(/%20/g," ")],
]) {
  test(`${method} contact intent is distinct from a lead and excludes private link data`, () => {
    const h = harness(); h.click(href);
    assert.equal(h.events.length, 1);
    const payload = JSON.parse(JSON.stringify(h.events[0]));
    assert.deepEqual(payload, ["event", `contact_${method}_click`, {contact_method:method,
      page_location:"https://jadewavesenterprise.com/products/hdpe-pipes/", page_referrer:"",
      page_title:"Jade Waves contact", transport_type:"beacon"}]);
    assert.doesNotMatch(JSON.stringify(payload), /Private|private|generate_lead/);
  });
}
test("dynamic email links and nested icon clicks are captured once", () => {
  const h=harness(); h.click("mailto:deep@jadewavesenterprise.com?subject=HDPE%20coupler");
  assert.equal(h.events.length,1);
});
test("unrelated destinations, cancelled clicks and non-primary clicks are ignored", () => {
  const h=harness();
  for (const href of ["/products/", "mailto:someone@example.test", "https://wa.me/123", "https://wa.me.evil.test/919998835503", "tel:123", "javascript:alert(1)"]) h.click(href);
  h.click("mailto:deep@jadewavesenterprise.com",{defaultPrevented:true});
  h.click("mailto:deep@jadewavesenterprise.com",{button:1});
  assert.equal(h.events.length,0);
});
for (const state of ["absent","throws"]) test(`contact navigation is unaffected when analytics is ${state}`, () => {
  const h=harness(state); assert.doesNotThrow(() => h.click("https://wa.me/919998835503"));
  assert.equal(h.events.length,0);
});
