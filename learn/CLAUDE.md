# learn/ — the course

The course: the statistics and theory behind capturing and processing well, for one student,
Denis. `curriculum-tree.md` is its map: the parts, where we are, what to open next.
`decisions.md` holds what the course agreed and rejected, and why, and where it came from. The
lessons sit beside them, one notebook each, with the tests that close a part. `reference/` holds
third-party texts.

## Lessons

- **A lesson is a small notebook in `learn/`.** Before each cell that shows an answer, Denis
  writes his guess into the notebook; the cell then shows the answer from his own frames. His
  closing notes go in the notebook's last cell. A lesson uses only code that already exists.
- **A lesson starts on the simplest frames that show its idea alone, and bias frames come
  first.** Complications (light, exposure time, the sky) are added one at a time in later
  lessons.
- **A lesson says in its text, not in a comment, what kind of frames it uses and what that
  means**: bias, dark, flat or light, at what gain and exposure, and what Denis should therefore
  expect. One plain sentence, before the first guess. In lesson 1.1 the words "bias frames" stood
  only in a code comment, and Denis took the frames for darks.
- **`reference/` (gitignored, third-party texts) is a source of hypotheses to check, never of
  constants.**
