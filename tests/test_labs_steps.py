"""Each lab README turns the `# Step` comments of one real function into `### Step N:` headings, and they must match the code.

Each lab README also has the five-part learner shape: hook and goal, one diagram with the console shot that
labs/README.md names (or terminal output), steps, a code pointer, and a self-check with learner issues."""

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SENTENCE = re.compile(r"are the `# Step` comments in `(\w+)`\.")
STEP = re.compile(r"\s*# Step \d+: (.*)")
EXCEPTIONS = 0
MINIMUM = 20 - EXCEPTIONS


def code_steps(name: str) -> list[list[str]]:
    """The step comments of every function with this name, one list per function."""
    found = []
    for path in sorted((ROOT / "src" / "hcpagents").glob("*.py")):
        source = path.read_text()
        lines = source.splitlines()
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
                matches = [STEP.match(line) for line in lines[node.lineno - 1 : node.end_lineno]]
                found.append([match.group(1) for match in matches if match])
    return found


STEP_HEADING = re.compile(r"(?m)^### Step (\d+): (.*)$")


def test_each_lab_steps_match_the_code():
    labs_with_steps = 0
    for readme in sorted((ROOT / "labs").glob("*/README.md")):
        text = readme.read_text()
        sentence = SENTENCE.search(text)
        if sentence is None:
            continue
        labs_with_steps += 1
        headings = STEP_HEADING.findall(text.split("## 4. Code Pointer")[0])
        assert [int(n) for n, _ in headings] == list(range(1, len(headings) + 1)), f"{readme.parent.name}: steps are not numbered 1, 2, 3"
        listed_steps = [title for _, title in headings[:-2]]
        assert listed_steps, f"{readme.parent.name}: no code steps"
        assert listed_steps in code_steps(sentence.group(1)), f"{readme.parent.name}: steps differ from the code"
        assert [title for _, title in headings[-2:]] == ["Run the lab", "Break it and watch the test fail"], readme.parent.name
    assert labs_with_steps >= MINIMUM


LEARNER_SECTIONS = ["## 1. Hook & Goal", "## 2. Picture & Mental Model", "## 3. Hands-On Steps", "## 4. Code Pointer", "## 5. Self-Check"]
ISSUES = "https://github.com/learnwithparam/enterprise-agentic-architecture/issues"
INDEX_ROW = re.compile(r"(?m)^\| \[.+?\]\(([\w-]+)/\) \| .+? \| (`[\w-]+`|Terminal only) \| .+? \|$")
SHOT = re.compile(r"!\[[^\]]+\]\(\.\./\.\./docs/product-walkthrough-shots/([\w-]+)-desktop\.webp\)")


def test_each_lab_has_the_learner_shape():
    screens = dict(INDEX_ROW.findall((ROOT / "labs" / "README.md").read_text()))
    labs = sorted(path.parent.name for path in (ROOT / "labs").glob("*/README.md"))
    assert sorted(screens) == labs, "labs/README.md must have one row, with a Screen, for every lab"
    for lab in labs:
        text = (ROOT / "labs" / lab / "README.md").read_text()
        for heading in LEARNER_SECTIONS:
            assert f"\n{heading}\n" in text, f"{lab}: missing {heading}"
        assert text.count("```mermaid") == 1, f"{lab}: needs exactly one Mermaid diagram"
        check = text.split("## 5. Self-Check")[1]
        assert check.count("**Question:**") >= 2 and check.count("**Question:**") == check.count("**Answer:**"), lab
        assert "**Next:**" in check, f"{lab}: part 5 ends with a Next line"
        assert re.search(rf"\]\({re.escape(ISSUES)}[/?]", check.split("### Try next")[1]), f"{lab}: Try next needs a learner issue link"
        shots = SHOT.findall(text)
        if screens[lab] == "Terminal only":
            assert not shots and "Expect:" in text, f"{lab}: a terminal-only lab shows its Expect line"
        else:
            assert shots == [screens[lab].strip("`")], f"{lab}: shows {shots}, labs/README.md names {screens[lab]}"
            assert (ROOT / "docs" / "product-walkthrough-shots" / f"{shots[0]}-desktop.webp").exists(), lab


def test_every_lab_and_the_walkthrough_open_with_the_hook_heading():
    """A page left in the old shape has no hook heading, so scripts/check-learner-pages.mjs fails it."""
    pages = sorted((ROOT / "labs").glob("*/README.md")) + [ROOT / "docs" / "walkthrough.md"]
    assert len(pages) == 24
    for page in pages:
        assert "\n## 1. Hook & Goal\n" in page.read_text(), f"{page.relative_to(ROOT)}: missing the hook heading"
