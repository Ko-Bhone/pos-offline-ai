const test = require("node:test");
const assert = require("node:assert/strict");
const {normalizeText} = require("../src")

const cases = require(
    "../../../../tests/fixtures/text_normalization/cases.json"
);

cases.forEach((item, index) => {
    test(`Shared case ${index + 1}: ${item.category}`, () => {
        const actual = normalizeText(item.input);
        assert.equal(actual, item.expected);
    })
});