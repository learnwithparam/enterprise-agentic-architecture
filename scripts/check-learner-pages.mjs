// Runs teach's learner clarity rules on README.md and every lab page, and the five-part shape on every lab and docs/walkthrough.md.
// learner-clarity.mjs and plain-english.mjs are byte-for-byte copies from the teach repo
// (teach's check-learner-copies.mjs fails a drift). Teach scopes the check to its own folders,
// so this file adds labs/ here instead of changing the shared copy.
import { readdirSync, readFileSync, existsSync } from "node:fs";
import { join } from "node:path";
import { HOOK_HEADING, learnerPages, pageProblems, run, shapeProblems } from "./learner-clarity.mjs";

const root = process.cwd();
const failures = run(root);
const pages = ["labs/README.md", "docs/walkthrough.md"];
const lessons = [];
for (const name of readdirSync(join(root, "labs")).sort()) {
  const rel = `labs/${name}/README.md`;
  if (existsSync(join(root, rel))) {
    pages.push(rel);
    lessons.push(rel);
  }
}
lessons.push("docs/walkthrough.md");
for (const rel of pages) {
  const text = readFileSync(join(root, rel), "utf8");
  const problems = pageProblems(text);
  // Every lab and the walkthrough must have the five parts. No lesson stays in the old shape.
  if (lessons.includes(rel)) {
    if (!text.includes(HOOK_HEADING)) problems.push(`missing the "${HOOK_HEADING}" heading; a lesson has the five parts`);
    else problems.push(...shapeProblems(text));
  }
  for (const problem of problems) failures.push(`${rel}: ${problem}`);
}
if (failures.length > 0) {
  console.log("Learner pages are not clear enough yet:");
  for (const failure of failures) console.log(`  ${failure}`);
  console.log(`${failures.length} problem(s). Fix the words, keep every code block, Expect line and token the same.`);
  process.exit(1);
}
console.log(`${pages.length + learnerPages(root).length} learner pages pass: grade 6 or below, sentences of 25 words or fewer, paragraphs of 5 sentences or fewer.`);
