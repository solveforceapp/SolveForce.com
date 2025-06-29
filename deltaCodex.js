const fs = require('fs');
const yaml = require('yaml');

// Load YAML definition of the Delta Codex
const codexData = yaml.parse(fs.readFileSync(__dirname + '/delta_codex.yaml', 'utf8'));

/**
 * Encode a string by inserting the Delta glyph before each character.
 * Example: "ABC" -> "ΔAΔBΔC"
 * @param {string} text
 * @returns {string}
 */
function encode(text) {
  return text.split('').map(ch => `Δ${ch}`).join('');
}

/**
 * Decode a string produced by encode(). It removes leading Delta glyphs.
 * @param {string} encoded
 * @returns {string}
 */
function decode(encoded) {
  return encoded.split('Δ').filter(Boolean).join('');
}

/**
 * Compute numerical difference between two values.
 * @param {number} a
 * @param {number} b
 * @returns {number}
 */
function computeDifference(a, b) {
  return b - a;
}

/**
 * Detects if a change has occurred between two values.
 * @param {any} oldVal
 * @param {any} newVal
 * @returns {boolean}
 */
function detectTrigger(oldVal, newVal) {
  return oldVal !== newVal;
}

/**
 * Evolves a numeric state by applying a delta.
 * @param {number} state
 * @param {number} delta
 * @returns {number}
 */
function evolveState(state, delta) {
  return state + delta;
}

/**
 * Stabilizes a numeric state toward an equilibrium value.
 * @param {number} state
 * @param {number} equilibrium
 * @returns {number}
 */
function reStabilizeSystem(state, equilibrium) {
  const diff = equilibrium - state;
  return state + diff;
}

module.exports = {
  codexData,
  encode,
  decode,
  computeDifference,
  detectTrigger,
  evolveState,
  reStabilizeSystem,
};
