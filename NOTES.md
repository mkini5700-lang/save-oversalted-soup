# Notes — Save the Oversalted Soup

Gate: UTF-8, 1–780 characters. Brief: at most 120 words, numbered steps
with amounts and times, ordinary kitchen staples, twenty minutes, one
closing line on why it works, no brands, no links.
Judge order: (1) a real rescue plan for a full pot; (2) it would really
work — amounts/timings credible, salt noticeably cut in time; (3) easy
to follow under stress, no guesswork; (4) wastes the least food;
(5) ends with one short plain why-it-works line.

## Four variants compared

1. **Potato soak** — simmer halved potatoes in the soup, lift them out.
   Easy and waste-light, but potatoes absorb mostly water; the salt
   concentration barely moves. Fails criterion 2, the one that matters
   most after being on-task. Rejected.
2. **Straight dilution** — top the full pot up with water. A full pot
   has no headroom, so this means a second pot, a thinner soup and a
   much bigger volume than guests need; flavour washes out with the
   salt. Works arithmetically, weak on 3 and 4. Rejected.
3. **Masking only** — lemon/vinegar, sugar, cream or olive oil, herbs.
   Fast and simple, but nothing leaves the pot: the salt is all still
   there and a far-too-salty soup stays far too salty. Fails 2.
   Rejected as a standalone; kept only as a finishing rebalance.
4. **Swap-and-save (winner)** — ladle out one-third of the broth and
   refrigerate it for a future pot, replace with the same volume of
   boiling water plus 300g unsalted frozen peas or grated carrot,
   simmer 8 minutes, taste and repeat a smaller 500ml swap if needed,
   then lemon, sugar and olive oil. This is the only approach that
   truly cuts concentration (about a third at once, more on the second
   swap) inside twenty minutes, wastes nothing (the removed broth
   seasons a later pot; the vegetables stay in), and needs only a
   ladle, kettle, jar and staples.

## Winner revisions

- Anchored amounts to a full 4-litre pot while keeping the one-third
  proportion, so other pot sizes scale without guesswork.
- Boiling (not cold) water and a kettle boiled in parallel keep the
  clock honest: roughly 3 minutes ladling + 8 simmer + optional 3 +
  2 rest, inside twenty minutes even with the second swap.
- Added "Add no stock cube" — the classic way a rushed cook re-salts
  the pot they just rescued.
- Cut an earlier 119-word draft to 115 words so hyphenated words
  cannot push any word counter over the 120-word brief limit.
- Serving with plain bread or rice dilutes each mouthful further
  without touching the pot again.

## Final entry check

- 660 characters including the trailing newline (gate 1–780).
- 115 words (brief maximum 120).
- Steps 1–4 in order, each with amounts and/or times; final line is
  the single why-it-works line; no brands, no links.
- `main.py` validates all of the above before writing, writes
  atomically with mode 0644 set before `os.replace`, and reads the
  file back byte for byte.
