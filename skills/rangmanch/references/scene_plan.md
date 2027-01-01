# Scene plan: plan every place before the shots

A film is planned in this order: **script → granth check → scene plan → shots**. The scene plan says, for the whole
story, where each line happens, at what time of day, what stands behind the people, and who stands where. Shots are
written only after it, and every shot points at one planned place. This keeps each film unique: two stories never
look like the same hills, trees and flowers.

## 1. List the places the text names
Read the granth passage, not the script. Write down every place in story order, with the text's own name and its
look as the text gives it: "Kedara in the Himalaya, a fire pit" (SB 10.88.17), "Kubera's Alaka, near the Sharavana
reeds" (VR 7.16), "the Yamuna bank under a kadamba". A place the text does not describe gets the plainest fitting
look, never an invented landmark.

## 2. Give each place its own look
In `make_plan.py`, before the first shot:

```python
KEDAR = f.place("kedar", "केदार क्षेत्र", sky="snow", granth="SB 10.88.17",
                set=[{"piece": "kedarnath"}, {"piece": "fire", "x": 0.62, "scale": 2}])
VAN = f.place("van", "वन में नारद से भेंट", sky="day", set=[{"piece": "banyan", "x": 0.82}, {"piece": "reeds"}, {"piece": "river"}])
...
f.shot(5, place=KEDAR, cast=[...])
f.shot(6, place=KEDAR, add=[{"piece": "smoke"}], cast=[...])   # add = extra pieces for this shot only
```

`plan.json` then carries a `places` table and each shot's `place`. Rules:
- **A real backdrop in every place.** Hills, trees, flowers, sun, clouds, lamps, mist and smoke only dress a place;
  at least one piece must say *where* (a temple, a ghat, a cowshed, a court, a cave, a yajna altar, a mountain).
  Use a full stage (references/plan_rules.md "Premium stages", and the place stages in engine/README.md) where
  one fits.
- **Time of day follows the story.** Morning worship at dawn, a night escape at night, a journey through the day.
  The sky changes only when the story's time changes, and a change of time is a `dissolve`.
- **Three or more places per film**, as the text moves. A story that truly stays in one place changes the view
  (a closer stage, a different side of the court, inside and outside) rather than repeating one frame.
- **Not the same as another film.** If two films would be built from the same places, give one its own: a
  different region (Vraj village, not "forest"), a different hour, a different stage. `check_scenes.py --all`
  lists look-alike films.

## 3. Block the people in each place
For each place, write who is in it and where they stand before writing actions:
- Speaker and listener face each other; the one who acts is nearer the middle and the camera focus.
- A god or guru stands higher or to one side with room around him; a crowd stays behind the leads.
- Keep every figure fully in frame (x between 0.12 and 0.88 at rest); someone at the edge must be walking in or
  out. Keep figures apart enough that weapons and arms do not cross another figure.
- Entrances and exits follow the story: who arrives walks in from the side they come from; who leaves walks or
  fades out.
- Props follow the text: a figure holds a bow only while the text gives it; it changes look (`opts`) only when
  the text changes it.

## 4. Check
`check_scenes.py <film>` (run by `katha.py board`) warns when a shot is "nowhere" (generic pieces only), when a line
names a place (कैलाश, लंका, गंगा, गोकुल, यज्ञ, मंदिर...) and its shot shows none of it, when a film has fewer than
three places, when a figure ends cut off at the edge, and (with `--all`) when two films look alike. Fix every
warning or say in the film's notes why the text keeps it so.

The check reads the words each shot really speaks: kplan writes `lines` (and `upto`/`from` for a line split with
`upto`) on every shot, so split lines do not shift later shots. Figurative oceans (भवसागर, कृपासागर) are not places,
and a sea shore counts as a shore. A warning that stays is often text-true: a goddess named before she reaches
earth, or a place spoken of from elsewhere ("the gopis of Braj", said in Mathura). Leave those, do not invent a set.
