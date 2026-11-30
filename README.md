# StarScreen Cinema: TDD practice project

A practice project for learning test-driven development. It has nothing to
do with your ToKa Fitness work, so mistakes here cost nothing.

## Files

- `booth.py`: a finished but buggy ticket booth, for manual testing only. Don't fix it.
- `tickets.py`: empty. You build it, one test at a time.
- `test_tickets.py`: empty. You write every test.
- `feature_cards.md`: the features for the pairs activity, in order.

## Running pytest

**With Python installed** (open this folder in VS Code, then in the terminal):

```
pip install pytest
python -m pytest -v
```

**Without Python, using Docker** (PowerShell, in this folder):

```
docker run --rm -it -v "${PWD}:/app" -w /app python:3.12-slim bash
pip install pytest
pytest -v
```

Keep that container open and run `pytest -v` again after every change.
Files you edit in VS Code show up inside it straight away.
To try the booth inside the container: `python booth.py`.

## The TDD cycle

1. **Red:** write one test for the next small rule. Run pytest. It must fail, and for the right reason.
2. **Green:** write the smallest code that makes it pass. Run pytest.
3. **Refactor:** tidy the code. Run every test again. Still green? Next rule.

## The golden rule

If a test fails, fix the code, not the test. Never edit, delete, skip or
weaken a test just to make it pass.
