const test = require("node:test")
const assert = require("node:assert/strict");
const { normalizeText } = require("../src")

test("Unicode normalization", () => {
    assert.equal(normalizeText("Cafe\u0301"), "café")
});

test("English case normalization", () => {
    assert.equal(normalizeText("COCA COLA"), "coca cola")
});

test("Myanmar digit conversion", () => {
    assert.equal(normalizeText("၅၀၀"), "500")
});

test("Whitespace normalization", () => {
    assert.equal(normalizeText("  coca   cola   "), "coca cola")
});

test("Unit normalization", () => {
    assert.equal(normalizeText("500ML"), "500 ml")
});

test("Mixed language normalization", () => {
    assert.equal(normalizeText("ကိုကာကိုလာ ၅၀၀ML"), "ကိုကာကိုလာ 500 ml")
});

test("Invalid input", () => {
    assert.throws(
        () => normalizeText(null), TypeError)
});