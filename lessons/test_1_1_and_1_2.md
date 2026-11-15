# Test - lessons 1.1 and 1.2

No notes, no notebooks, no `results/`. Write your answer under each question.
Short answers are fine. "I don't know" is a fine answer too: it tells us what to go back to.

The numbers are from your own bias frames: gain 100, offset 15, -10 C.

**Taken 2026-11-15**, in chat, one question at a time, without notes. Denis's answers are
copied below word for word; Claude's mark follows each one. This is an early check, not the
end-of-part test: that one comes after lesson 1.3.

**Result: 7 of 7 right in idea. Six complete; question 6 missed two pieces.** The gap from
lesson 1.2 ("why a square root") has mostly closed. What is left is the arithmetic step from
"the squares add" to the square root. Ask it again in the end-of-part test.

## 1. One value

You shoot one bias frame. Row 100, column 200 reads 70 counts.
What is the noise of that pixel?

**My answer:** impossible to determine with a single test

**Mark: right.** Noise is the scatter of one pixel over many frames. One value has no scatter.

## 2. What is in a bias frame

A bias frame has a middle and a spread. What does each one stand for?
And why is a bias frame the place to look at them?

**My answer:** middle - pedestal. spread - noise. on bias frame this noise is read noise
because it doesn't contain any further signals

**Mark: right, all three parts.**

## 3. Only in bias frames?

Is read noise only in bias frames? Say why or why not.

**My answer:** on all frames. on bias frames it is easier to see, as there is nothing else

**Mark: right.** The camera adds it every time it reads a pixel: darks, flats and lights too.

## 4. Twenty frames against four hundred

The same pixel. From 20 frames its spread came out 1.23. From 400 frames it came
out 1.44. Which one is the noise of one frame? And why do they differ?

**My answer:** 1.44. 20 frames' noise is noisier than 400 frames noise, so it is not as
precise. by chance 20 frames were more homogen than 400 and than real life

**Mark: right.** One sharpening: both numbers measure the same thing, the noise of one frame;
1.44 is the better-known measure of it. More frames do not change the noise, only pin it down.

## 5. Numbers

One frame scatters by 1.44 counts.

- a. What is the spread of an average of 9 frames?
- b. Of 100 frames?
- c. You want the spread down to 0.36. How many frames do you average?
- d. You have 16 frames and add 48 more, to 64. How much does the noise drop?

**My answer:** a. 1.44/3, b. 1.44/10, c. (1.44/0.36)^2, d. twice

**Mark: right, all four.** 0.48; 0.144; 16 frames; it halves (√64 / √16 = 2) for four times
the frames.

## 6. Why a square root

Four frames do not cut the noise to a quarter. Why a square root, and not plain
dividing by four? In your own words.

**My answer:** because in 4 frames push goes in opposite ways and cancel each other out.
squares are always positive and have the same directions - therefore they add up

**Mark: right at the core, two pieces missing.**
- Why the pushes cancel: the frames are *independent*, one frame's push says nothing about the
  next. (Question 7 shows he knows this.)
- The step to the root: squares add, so 4 frames give 4 x 1.44²; the spread is the root,
  1.44 x √4 = 1.44 x 2; the average divides by 4, giving 1.44 / 2.

## 7. The same frame four times

You take one bias frame, copy it four times, and average the four copies.
What is the spread of that average? Why?

**My answer:** same as on the original frame, because tests are not independent. there is no
new information gained by cloning the same measurement.

**Mark: right.** The four copies share one push, so nothing cancels: the spread stays 1.44.
