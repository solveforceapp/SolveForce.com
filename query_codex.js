const codex = require('./roman_codex.json');

const term = process.argv[2];

if (!term) {
  console.log('Usage: node query_codex.js <roman numeral or value>');
  process.exit(1);
}

let entry;
if (term.toLowerCase() === "random") {
  entry = codex[Math.floor(Math.random() * codex.length)];
} else {
  entry = codex.find(e => e.roman.toLowerCase() === term.toLowerCase() || e.value === term);
}
if (entry) {
  console.log(`${entry.roman} (${entry.value}): ${entry.concept} -> ${entry.interpretation}`);
} else {
  console.log('Entry not found');
}
