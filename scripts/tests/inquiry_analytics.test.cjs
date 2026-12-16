"use strict";

// Offline DOM/fetch mocks execute the shared source without submitting an inquiry.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { resolve } = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");
const source = readFileSync(resolve(__dirname, "../../templates/material-ledger.js"), "utf8");

function createHarness(options = {}) {
  const events = [];
  const calls = [];
  const button = { disabled: true, textContent: "Send requirement ↗" };
  const note = { textContent: "", dataset: {}, setAttribute() {} };
  const values = new Map(Object.entries({
    request_type: "Quote", product: "Silica Sand", company_website: "",
    name: "Private Buyer", email: "private@example.test", phone: "+15555550100",
    company: "Private Business", application: "Private application", notes: "Private free text",
    destination: "Private destination", volume: "Private volume", packing_size: "Private packing",
    "g-recaptcha-response": "private-captcha-token", ...options.values,
  }));
  let submit;
  let resets = 0;
  let captchaResets = 0;
  const attributes = new Map();
  const form = {
    dataset: { recaptchaConfigured: options.configured === false ? "false" : "true", ...options.dataset },
    elements: { namedItem(name) {
      if (name !== "request_type" || !options.requestOptions) return null;
      return {tagName: "SELECT", options: options.requestOptions.map(value => ({value})),
        get value() {return values.get(name);}, set value(value) {values.set(name, value);}};
    } },
    querySelector(selector) { return selector === "[data-form-note]" ? note : button; },
    addEventListener(type, callback) { if (type === "submit") submit = callback; },
    reportValidity() { return options.valid !== false; },
    setAttribute(key, value) { attributes.set(key, value); },
    removeAttribute(key) { attributes.delete(key); },
    reset() { resets++; values.clear(); },
  };
  const document = {
    querySelector(selector) {
      if (selector === '.contact-details a[href^="mailto:"]' && options.fallbackEmail) return {getAttribute() {return options.fallbackEmail;}};
      return null;
    },
    querySelectorAll(selector) { return selector === "[data-inquiry-form]" ? [form] : []; },
    getElementById() { return null; },
    documentElement: { classList: { remove() {} } },
    body: { classList: { add() {} } },
    title: "Private title must not enter analytics",
    createElement() {
      return { content: { textContent: "" }, set innerHTML(value) { this.content.textContent = value.replace(/<[^>]*>/g, ""); } };
    },
  };
  const location = {
    href: "https://jadewaves.com/products/silica-sand/?email=private@example.test#private",
    origin: "https://jadewaves.com", pathname: "/products/silica-sand/",
  };
  const window = {
    location,
    matchMedia() { return { matches: true, addEventListener() {} }; },
    grecaptcha: { reset() { captchaResets++; } },
  };
  if (options.analytics !== "absent") {
    window.gtag = (...args) => {
      if (options.analytics === "throws") throw new Error("Analytics unavailable");
      events.push(args);
    };
  }
  const fetch = async (...args) => {
    calls.push(args);
    if (options.fetch) return options.fetch(...args);
    if (options.networkError) throw new Error("Network unavailable");
    return {
      ok: options.ok !== false,
      json: async () => {
        if (options.invalidJson) throw new Error("Invalid JSON");
        return Object.hasOwn(options, "result") ? options.result : { success: true };
      },
    };
  };
  class MockFormData {
    constructor() { this.values = new Map(values); }
    get(key) { return this.values.get(key) ?? null; }
    forEach(callback) { this.values.forEach(callback); }
  }
  vm.runInNewContext(source, {
    window, document, location, fetch, FormData: MockFormData,
    sessionStorage: { getItem() { return options.pendingRequest || null; }, removeItem() {} }, URL,
  }, { filename: "material-ledger.js" });
  return {
    events, calls, button, note, attributes,
    submit: () => submit({ preventDefault() {} }),
    get resets() { return resets; },
    get captchaResets() { return captchaResets; },
  };
}

test("confirmed success emits one bounded GA4 lead before reset, without personal data or URL query", async () => {
  const harness = createHarness();
  await harness.submit();
  assert.equal(harness.events.length, 1);
  assert.deepEqual(JSON.parse(JSON.stringify(harness.events[0])), ["event", "generate_lead", {
    request_type: "Quote", product: "Silica Sand",
    page_location: "https://jadewaves.com/products/silica-sand/",
    page_referrer: "", page_title: "Jade Waves inquiry",
  }]);
  assert.equal(harness.resets, 1);
  assert.equal(harness.captchaResets, 1);
  assert.equal(harness.note.dataset.state, "success");
  assert.equal(harness.button.disabled, false);
  assert.equal(harness.attributes.has("aria-busy"), false);
});

for (const [applicationInquiry,request_type,expected] of [['power','TDS','technical_requirements'],['quartz','Sample','sample_evaluation']]) {
  test(`application ${applicationInquiry} records ${expected} only on confirmed success`,async()=>{
    const h=createHarness({dataset:{applicationInquiry,inquiryLanguage:'vi'},values:{request_type}});
    assert.equal(h.events.length,0);await h.submit();
    const payload=h.events[0][2];assert.equal(payload.inquiry_intent,expected);
    assert.equal(payload.application,applicationInquiry==='power'?'boiler_bed':'ceramics_tiles');
    assert.equal(payload.content_language,'vi');assert.equal(JSON.stringify(payload).includes('Private'),false);
    assert.match(h.note.textContent,/Đã gửi yêu cầu/);
  });
}
test('application delivery failure emits no lead and preserves the enquiry in Vietnamese',async()=>{
  const h=createHarness({dataset:{applicationInquiry:'quartz',inquiryLanguage:'vi'},networkError:true});
  await h.submit();assert.equal(h.events.length,0);assert.equal(h.resets,0);assert.match(h.note.textContent,/Chưa gửi được/);
});
test('application identifiers cannot be arbitrary text or inherited object keys',async()=>{
  for(const applicationInquiry of ['private@example.test','__proto__','toString']) {
    const h=createHarness({dataset:{applicationInquiry,inquiryLanguage:'private'}});await h.submit();
    assert.equal('application' in h.events[0][2],false);
  }
});
test('Vietnamese CAPTCHA failure does not contact the endpoint',async()=>{
  const h=createHarness({dataset:{inquiryLanguage:'vi'},values:{'g-recaptcha-response':''}});await h.submit();
  assert.equal(h.calls.length,0);assert.match(h.note.textContent,/hoàn thành xác minh/);
});

for (const request_type of ["Quote", "Sample", "TDS", "General Inquiry"]) {
  test(`supported request ${request_type} is preserved`, async () => {
    const harness = createHarness({ values: { request_type, product: "Kaolin (China Clay)" } });
    await harness.submit();
    assert.equal(harness.events[0][2].request_type, request_type);
    assert.equal(harness.events[0][2].product, "Kaolin (China Clay)");
  });
}

for (const product of ["Pebbles", "Colour-Coated Silica Sand", "Glass Chips", "Grout Sand", "Marble Chips"]) {
  test(`confirmed decorative inquiry uses bounded catalogue label: ${product}`, async () => {
    const harness = createHarness({ values: { product, request_type: "Sample" } });
    assert.equal(harness.events.length, 0);
    await harness.submit();
    assert.equal(harness.events.length, 1);
    assert.equal(harness.events[0][2].product, product);
    assert.equal(harness.events[0][2].request_type, "Sample");
    assert.equal(JSON.stringify(harness.events).includes("Private"), false);
  });
}

test("unknown or personal request/product text is replaced with fixed labels", async () => {
  const harness = createHarness({ values: { request_type: "private@example.test", product: "Private free text" } });
  await harness.submit();
  assert.equal(harness.events[0][2].request_type, "General Inquiry");
  assert.equal(harness.events[0][2].product, "Unspecified");
});

test("decorative forms ignore an unsupported pending TDS request instead of blanking Sample", async () => {
  const harness = createHarness({values: {request_type: "Sample", product: "Glass Chips"},
    requestOptions: ["Sample", "Quote", "General Inquiry"], pendingRequest: "TDS"});
  await harness.submit();
  assert.equal(harness.events[0][2].request_type, "Sample");
});

test("supported pending requests still prefill decorative forms", async () => {
  const harness = createHarness({values: {request_type: "Sample", product: "Grout Sand"},
    requestOptions: ["Sample", "Quote", "General Inquiry"], pendingRequest: "Quote"});
  await harness.submit();
  assert.equal(harness.events[0][2].request_type, "Quote");
});

test("error fallback shows the plain email address, not the draft query payload", async () => {
  const harness = createHarness({ok: false, fallbackEmail: "mailto:deep@jadewavesenterprise.com?subject=Private%20selection&body=Private%20draft"});
  await harness.submit();
  assert.ok(harness.note.textContent.includes("Please email deep@jadewavesenterprise.com."));
  assert.equal(harness.note.textContent.includes("subject="), false);
  assert.equal(harness.note.textContent.includes("Private"), false);
});

for (const [name, options] of [
  ["invalid form", { valid: false }],
  ["captcha unavailable", { configured: false }],
  ["captcha missing", { values: { "g-recaptcha-response": "" } }],
]) {
  test(`${name} never submits or records a lead`, async () => {
    const harness = createHarness(options);
    await harness.submit();
    assert.equal(harness.calls.length, 0);
    assert.equal(harness.events.length, 0);
    assert.equal(harness.resets, 0);
  });
}

for (const [name, options] of [
  ["HTTP failure despite success body", { ok: false }],
  ["success false", { result: { success: false } }],
  ["success string", { result: { success: "true" } }],
  ["ambiguous empty response", { result: {} }],
  ["null response", { result: null }],
  ["invalid JSON", { invalidJson: true }],
  ["network failure", { networkError: true }],
]) {
  test(`${name} records no lead and restores the form`, async () => {
    const harness = createHarness(options);
    await harness.submit();
    assert.equal(harness.events.length, 0);
    assert.equal(harness.resets, 0);
    assert.equal(harness.note.dataset.state, "error");
    assert.equal(harness.button.disabled, false);
    assert.equal(harness.attributes.has("aria-busy"), false);
  });
}

test("honeypot acknowledgement is excluded even when endpoint returns success true", async () => {
  const harness = createHarness({ values: { company_website: "https://spam.example.test" } });
  await harness.submit();
  assert.equal(harness.calls.length, 1);
  assert.equal(harness.events.length, 0);
  assert.equal(harness.resets, 1);
  assert.equal(harness.note.dataset.state, "success");
});

for (const analytics of ["absent", "throws"]) {
  test(`analytics ${analytics} cannot interfere with confirmed form success`, async () => {
    const harness = createHarness({ analytics });
    await harness.submit();
    assert.equal(harness.events.length, 0);
    assert.equal(harness.resets, 1);
    assert.equal(harness.captchaResets, 1);
    assert.equal(harness.note.dataset.state, "success");
    assert.equal(harness.button.disabled, false);
  });
}

test("rapid duplicate submission sends once and records once after confirmation", async () => {
  let complete;
  const pending = new Promise((resolve) => { complete = resolve; });
  const harness = createHarness({ fetch: () => pending });
  const first = harness.submit();
  await harness.submit();
  assert.equal(harness.calls.length, 1);
  assert.equal(harness.events.length, 0);
  complete({ ok: true, json: async () => ({ success: true }) });
  await first;
  assert.equal(harness.events.length, 1);
  assert.equal(harness.resets, 1);
});

test("failed first attempt can be retried and records only the successful attempt", async () => {
  let attempts = 0;
  const harness = createHarness({ fetch: async () => {
    attempts++;
    return { ok: true, json: async () => ({ success: attempts > 1 }) };
  } });
  await harness.submit();
  assert.equal(harness.events.length, 0);
  await harness.submit();
  assert.equal(harness.calls.length, 2);
  assert.equal(harness.events.length, 1);
});
