// rangmanch BHAKTI PACK 6, people: the plain figures of a katha dressed as the people of the granth.
// The base library's generic villager (checked kurta, turban, beard), messenger (cap), sage (turban, robe), king
// (European crown), soldier (plumed helmet) and veiled woman belong to other stories. In a katha a villager wears a
// dhoti and angavastra with a pagdi and tilak, a rishi wears his jata and a saffron cloth, a king a mukut, a woman
// a sari with the pallu over her head. Loads after the other packs and only replaces these PERSON_TYPES entries,
// so every figure a film already names keeps its role; a plan's own opts still override any of these.
'use strict';
(function () {
  const T = PERSON_TYPES;
  // a Vraj / Ayodhya villager: white dhoti with a red border, saffron angavastra, saffron pagdi, tilak, clean-shaven
  T.villager = { costume: 'dhoti', dhotiColor: 'white', border: 'oxblood', sashColor: 'saffron', headwear: 'turban', turbanColor: 'saffron',
    beard: 'none', held: 'none', pattern: 'plain', color: 'white', skin: 'brown', tilak: true };
  // a royal messenger (doota): the same dress with a red pagdi, a scroll in hand
  T.messenger = { costume: 'dhoti', dhotiColor: 'white', border: 'teal', sashColor: 'teal', headwear: 'turban', turbanColor: 'oxblood',
    beard: 'none', held: 'scroll', pattern: 'plain', color: 'white', skin: 'medium', tilak: true, scale: .96 };
  // a rishi or brahmana elder: jata bun, white beard, saffron cloth, rudraksha, tripundra, staff
  T.sage = { costume: 'robe', color: 'saffron', pattern: 'plain', headwear: 'jata_bun', jataLow: false, hair: '#6a5c4e', beard: 'full',
    beardColor: '#ece6da', held: 'staff', skin: 'medium', tilak: true, rudraksha: true, old: true, stoop: 7 };
  // a king of the katha: mukut, pitambar dhoti, jewels, an angavastra; no sceptre unless the plan gives one
  T.king = { costume: 'dhoti', dhotiColor: 'pitambar', border: 'royal_red', sashColor: 'royal_red', headwear: 'mukut', crownH: .8,
    beard: 'short', held: 'none', pattern: 'plain', color: 'white', skin: 'olive', jewel: true, tilak: true };
  // a soldier of an Indian army: the warrior's dhoti and pagdi, a spear; no plumed helmet
  T.warrior = { costume: 'dhoti', headwear: 'turban', turbanColor: 'terracotta', beard: 'short', held: 'spear', pattern: 'plain', color: 'white',
    border: 'oxblood', skin: 'brown', sashColor: 'oxblood', tilak: true, scale: .97 };
  // a queen: sari, mukut, jewels
  T.queen = { costume: 'dress', sari: true, headwear: 'mukut', crownH: .6, beard: 'none', held: 'none', pattern: 'buti', color: 'terracotta',
    skin: 'medium', female: true, jewel: true, longHair: true, scale: .95 };
  // every rishi wears his jata high; the low grey bun read as a cap
  for (const k of Object.keys(T)) if (T[k] && T[k].jataLow && k !== 'sage') T[k] = { ...T[k], jataLow: false, hair: T[k].hair === '#8e8679' ? '#6a5c4e' : T[k].hair };
  const _opts = personOpts;
  personOpts = function (type, opts = {}) {
    const o = _opts(type, opts);
    if (type === 'woman') { // a village woman: a sari with its pallu over the head, no crown
      Object.assign(o, { sari: opts.sari ?? true, headwear: opts.headwear ?? 'veil', tiara: false, jewel: opts.jewel ?? false,
        color: opts.color ?? 'saffron', pattern: opts.pattern ?? 'buti' });
    }
    if (o.headwear === 'cap') o.headwear = 'turban'; // the cap belongs to other stories
    // a rishi, villager or messenger never wears a green robe or kurta: saffron for a rishi, white for the rest
    const plain = ['sage', 'villager', 'messenger'].includes(o.type) || ['man', 'oldman', 'old_man'].includes(type);
    if (plain && ['sage', 'teal', 'green', 'parvati_green'].includes(o.color)) o.color = o.type === 'sage' ? 'saffron' : 'white';
    if (plain && o.pattern === 'checks') o.pattern = 'plain';
    if (o.headwear === 'helmet_plume' && !opts.headwear) o.headwear = 'turban';
    return o;
  };
})();
