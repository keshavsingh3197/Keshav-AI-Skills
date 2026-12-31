# Caption modes

`plan.json` -> `captions.mode`. The engine draws the cards; `scripts/make_cards.py` makes them. In every mode the
**script gives the text** and the voice gives the times, so captions never inherit whisper's spelling.

| mode | shows | write script.txt in | font (engine/fonts) | good for |
|---|---|---|---|---|
| `hindi` | Hindi in Devanagari, small cards in the picture, one gold accent word | Devanagari (`हनुमान जी को बस एक बूटी लानी थी।`) | Tiro Devanagari Hindi (58 px at 9:16, 46 px at 16:9); `"font": "sans"` in `captions` switches to Poppins Devanagari Bold | a Hindi voice for Indian viewers (the default) |
| `hinglish` | Hindi in Roman letters, drawn in small caps, word-by-word highlight | Hinglish (`Hanuman ji ko bas ek booti laani thi`) | Cormorant Bold small caps (66 px at 9:16) | viewers who speak Hindi but read Roman letters fastest on a phone |
| `en_smallcaps` | English in small capitals, word-by-word highlight | English | Cormorant Bold small caps; `"font": "cinzel"` in `captions` switches to Cinzel Black | an English voice; or a Hindi voice for an English-reading audience (needs a translated script, see below) |
| `none` | no captions | anything | - | when the user adds captions in their editor, or a pure-picture film |

Cards (`hinglish` and `en_smallcaps`; `hindi` see below): 2-5 words, a new card after punctuation (`. , ? ! ; :`), after a pause over 0.35 s and at the end
of each script line. The engine draws the spoken word in gold (#f2be55) with a soft glow, said words in ivory (#f3e4c0) and
upcoming words in ivory at 40 %, on a soft dark band. It puts each card low (78 % of the height) or high (16 %), whichever
has no face behind it; `"pos": "high"` or `"low"` on a card forces it.

## How the timing is matched
1. Script words are matched to the timed words (Gemini line times, edge-tts boundaries or faster-whisper) after
   normalising: lower case, no punctuation.
2. Where words do not match one for one (a number read out as words, whisper's rough spelling), the unmatched script
   words share the time of the unmatched stretch by letter count.
3. When the script and the timings are in different alphabets (a `hinglish` script against Devanagari whisper output),
   almost nothing matches. Then each script line is placed between the pauses and sentence marks whisper heard, and its
   words share that stretch by letter count. Timing is then good to about a word; check two or three cards on the storyboard.

Tested 2026-12-04: Hindi edge-tts voice (`hi-IN-MadhurNeural`) + Devanagari script (the 54 s Sanjeevani film) = 100 %
matched, 38 cards of 2-4 words.

## Per mode
**en_smallcaps.** Write the script in sentence case; the engine sets small caps. Keep digits as digits.
For a Hindi voice with English captions, keep a second file `script_en.txt` with the same number of lines, translated
line by line, and run make_cards with `--script script_en.txt`: each English line is spread over the time of its Hindi line.

**hinglish.** One spelling per word across the film (ek / aik: pick one). Common choices: `hai`, `nahi`, `kya`, `aur`,
`mein`, `ki`, `ke`, `ne`, `ji`. Divine names in their usual Roman form (Shri Ram, Hanuman ji, Mahadev, Shri Krishna).

**hindi.** Write real Devanagari (not Roman). End sentences with the danda `।`; commas mark breath phrases.
`make_cards.py --mode hindi --accent "राम हनुमान संजीवनी ..."` makes the cards:
- split only on spaces (a word is never broken), 2-4 words a card, never across a script line; a phrase ends at `। ? , !`;
- a card never starts with a postposition or helper verb (`को ने में से पर थी था है हुए पड़े दी दिया रहे गए ही भी` ...) and
  never ends on a word that needs the next one (`तो और एक के की का वो हर`);
- the danda and commas are dropped from the shown words, `?` is kept;
- one gold accent word per card (`"accent": true`): the first `--accent` word found in the card (put names and the key
  nouns of the story there, most important first), else the card's longest content word. Change one by hand in
  captions.json when a moment beats the name ("हनुमान जी **उड़े**");
- a card stays up through a short pause until 0.2 s before the next one, at most 0.8 s after its last word (`--hold`).

The engine draws Hindi cards smaller and inside the picture: the accent word in gold (#f2be55) with a glow, the word
being said a touch brighter and larger, words still to come dimmed, on a soft dark oval. **Band placement is
automatic:** each card is tested against every puppet part and hung piece at five moments; it goes `low` (lower
middle, 65.5 % of the height at 9:16) when that crosses nothing, else `top` (free sky above the heads, 18.5 %, below the
curtain and the phone's top bar), else `foot` (the ground under the feet, 76.5 %, still above the bottom 20 % that
the app's own caption covers) or `base` (79 %, under a floor crack), else the band with the least overlap (`high`, the middle, is last). A shot with a
title plate owns the top band, so its cards never go there. Among free bands a dark one is taken before a bright one (a gold
beam, a pale sky), and on bright scenery the words get a dark strip and outline. `"pos": "low" | "top" | "foot" | "base" | "high"` on a card forces it.
Title plates in a Hindi film take `"title": {"hindi": "संजीवनी"}`: Yatra One in gold on a temple-arch (toran) plate;
`"font": "sans"` uses Poppins Devanagari, `"shape": "arch"` the plain arch. Check every card and plate on the storyboard.

**none.** `make_cards.py --mode none` writes an empty list; everything else (timing, plan anchors) still uses words.json.
