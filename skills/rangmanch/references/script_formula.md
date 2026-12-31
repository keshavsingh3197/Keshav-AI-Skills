# Script formula

A katha film is one breath long: 30-60 seconds. Five beats, in this order.

| beat | where | what it does | test |
|---|---|---|---|
| 1. Opening | 0-4 s | one line that draws the viewer into the prasang ("why did Hanuman ji go down into Patal?") | under 4 s spoken (about 8 words); no greeting, no "in this video" |
| 2. The katha | to ~60 % | who, where, what happened, one moment per line, as the granth tells it | each line is one picture; no line over ~12 words |
| 3. The turn | 60-80 % | where grace, bhakti or dharma shows itself (the pillar opens, the ring heap appears) | starts with Tab / Lekin / But or is plainly the turn |
| 4. Teaching | after the turn | the bhav of the katha in one line, ideally a line or its sense from the granth | one sentence, under 10 words |
| 5. CTA | last line or the curtain | "Jai Shri Ram" or a follow ask, or just the handle on the curtain | the handle is the user's own |

**Length:** words = seconds x 2.1 (a calm kathavachak, about 126 words a minute). 45 s is about 95 words; leave room
for pauses: a held beat before the turn and before the teaching.

**Lines:** write one spoken line per text line in `script.txt`. Each line becomes a voice part, and usually a shot.
`{pause 0.6}` inside a line adds 0.6 s of silence (not spoken, not captioned).

## Sources (the GRANTH CHECK, SKILL.md step 3)
- **Ramayana:** Valmiki Ramayana (kand and sarga) or Ramcharitmanas (kand and doha / chaupai).
- **Shri Krishna:** Bhagavata Purana (skandha and adhyay), Harivamsha; the Gita by adhyay and shloka.
- **Mahabharata:** by parva and adhyay.
- **Mahadev, Mata Parvati, Ganesh ji:** Shiva Purana (samhita and adhyay), Ganesha Purana.
- **Durga Maa:** Devi Mahatmya (Durga Saptashati, adhyay), Devi Bhagavata.
- **Vishnu's avatars, Narasimha and Prahlad, Gajendra:** Bhagavata Purana, Vishnu Purana.
- **Hanuman ji:** Valmiki Ramayana (Sundar Kand), Ramcharitmanas, Hanuman Chalisa for the bhav.
A prasang sung in the katha tradition but not in the main granth (for example Ram's ring in Patal Lok) is named as
such in the check, never presented as from a granth it is not in.

## Language
- **Hindi:** simple spoken Hindi with the respectful forms (Shri Ram, Mata Sita, Hanuman ji, Bhagwan Shri Krishna,
  Mahadev). Devanagari or Hinglish as the user wants; captions follow `caption_modes.md`. Sanskrit names spelled as
  the granth does; check how the voice says them (SKILL.md step 4, `--say`).
- **English:** short words, calm and reverent, no slang; keep the Sanskrit names (Shri Ram, not "Rama the hero").
- Never "myth", "legend", "mythology", "story character" or "fictional": say katha, leela, prasang, avatar.

## Checklist before showing the script
- [ ] Opening under 4 s and it draws the viewer in.
- [ ] The turn lands between 60 % and 80 % of the running time.
- [ ] One-line teaching; the CTA is the user's.
- [ ] Word count within 10 % of seconds x 2.1.
- [ ] Every line has a row in `granth_check.md`, with the granth and where in it.
- [ ] Nothing a figure would have to do that the library cannot show, and nothing irreverent (see `plan_rules.md`).

## Example (Prahlad and Narasimha, Bhagavata Purana, skandha 7; about 85 words)
```
एक बालक ने कहा, भगवान हर जगह हैं।                                   <- opening
उसके पिता हिरण्यकशिपु ने भगवान को अपना शत्रु माना था।
उसने प्रह्लाद को डराया, {pause 0.4} पर प्रह्लाद नारायण का नाम जपता रहा।
क्रोध में राजा ने पूछा, क्या तेरा भगवान इस खंभे में भी है?
प्रह्लाद ने कहा, हाँ पिताजी। {pause 0.6}
तब खंभा फटा, {pause 0.5} और भगवान नरसिंह प्रकट हुए।              <- the turn
न मनुष्य, न पशु, न दिन, न रात।
भगवान ने अपने भक्त की रक्षा की।
{pause 0.5} जो सच्चे मन से पुकारे, भगवान उसके पास हैं।              <- teaching
```
(CTA is the handle on the closing curtain.) The matching plan is `engine/examples/narasimha.plan.json`.
