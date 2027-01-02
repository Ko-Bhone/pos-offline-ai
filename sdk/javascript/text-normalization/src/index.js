"use strict";

const MYANMAR_DIGITS = "၀၁၂၃၄၅၆၇၈၉"

const WHITESPACE_PATTERN =
    /[\t-\r \u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+/g;

const UNIT_PATTERN =
    /(^|[^a-z0-9])([0-9]+(?:\.[0-9]+)?) *(kg|mg|ml|g|l)(?![a-z0-9])/g;

const MYANMAR_WHITESPACE_PATTERN =
    /(?<=[\u1000-\u102A\u102B-\u103E]) +(?=[\u1000-\u102A\u102B-\u103E])/gu;

const MYANMAR_ORDER_PATTERN =
    /\u103A\u1037/gu;

function normalizeUnicode(text) {
    return text.normalize("NFC");
}

function normalizeCase(text) {
    return text.replace(/[A-Z]/g, (char) => {
        return char.toLowerCase();
    });
}

function normalizeDigits(text) {
    return text.replace(/[၀-၉]/g, (digit) => {
        return String(MYANMAR_DIGITS.indexOf(digit));});
}

function normalizeWhitespace(text){
    return text
        .replace(WHITESPACE_PATTERN, " ")
        .replace(/^ +| +$/g, "");
}

function normalizeUnits(text) {
    return text.replace(UNIT_PATTERN, "$1$2 $3");
}

function normalizeMyanmarWhitespace(text){
    return text.replace(MYANMAR_WHITESPACE_PATTERN, "");
}

function normalizeMyanmarOrder(text){
    return text.replace(MYANMAR_ORDER_PATTERN, "\u1037\u103A")
}

function normalizeText(text) {
    if (typeof text !== "string") {
        throw new TypeError("Input must be a string")
    }

    text = normalizeUnicode(text);
    text = normalizeCase(text);
    text = normalizeDigits(text);
    text = normalizeWhitespace(text);
    text = normalizeUnits(text);
    text = normalizeMyanmarWhitespace(text);
    text = normalizeMyanmarOrder(text);

    return text;

}

module.exports = {normalizeText};

