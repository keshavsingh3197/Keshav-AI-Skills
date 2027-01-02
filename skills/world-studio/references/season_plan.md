# Bodo season 1: 50 episodes

The owner's brief (2026-12-31): 50 no-words episodes, each a **new story, new gags, new emotion**, in the spirit of
classic silent slapstick, for every country. Each episode has a want, a clock, stakes shown in a thought bubble, three
escalating failures, a big set piece, and a warm ending. Never two episodes in a row in the same set
(`check_episode.py` enforces this and the gag ledger).

**Sets** (build each once in `props.py`, reuse in rotation): kitchen (built), garden (built), living room, bathroom,
barber shop, supermarket, park, beach, street + bus stop, laundromat, gym, snowy street, campsite, cinema, train
carriage, swimming pool, museum, restaurant, office, hospital waiting room, airport, fairground.

**Cast**: Bodo (lead), Lulu (friend, kind, giggles), Ferro (snooty tall neighbour, softens at the end). Add new
original characters only when a story needs them (a baby, a grandma, a shop clerk), drawn in `toon.py`.

**Emotions to rotate**: laugh (every ep), thrill (chase or race against time), worry (stakes bubble), surprise
(reveal), warmth (friend or neighbour moment), pride (small win), mischief (sly plan), relief (save at the last
second).

| # | title | set | want + clock | stakes (bubble) | signature gags | warm ending |
|---|---|---|---|---|---|---|
| 1 | The Birthday Cake | kitchen | bake Lulu's cake by 5 | Lulu sad, no cake | flour fall, egg juggle, mixer splatter, giant cake | sneeze-laugh with Lulu |
| 2 | The Fence | garden | paint the fence before Ferro returns | Ferro sneering | lid pop, runaway roller, loose plank, hose face, wet bench | sprinkler dance with Ferro |
| 3 | The Flat-Pack Wardrobe | living room | build a wardrobe before bedtime | clothes pile collapses | one screw left over, upside-down door, trapped inside, spinning drill | Lulu's tiny screwdriver fixes it |
| 4 | The Haircut | barber shop | a smart haircut before a photo | photo with messy hair | sneeze clippers stripe, mirror confusion, spinning chair, hat cover-up | the stripe becomes a trend |
| 5 | Supermarket Sweep | supermarket | buy 5 items before closing | locked out, empty fridge | runaway trolley, tower of cans, slippery aisle, wrong queue | the cashier saves the last item |
| 6 | Snowman Showdown | snowy street | build the best snowman | Ferro's snowman wins | snowball avalanche, carrot nose thief, frozen tongue, sledge chase | snowmen hold hands |
| 7 | The Picnic | park | a perfect picnic for Lulu | rain on the picnic | wind steals blanket onto Ferro, deckchair trap, jam jar lid stuck, a rain cloud that follows only Bodo, kite on Ferro's head | picnic under one umbrella (no insects: animals are skipped) |
| 8 | Laundry Day | laundromat | wash the lucky jumper | jumper ruined | foam monster, shrinking jumper, sock thief machine, spin cycle ride | the tiny jumper fits Lulu's teddy |
| 9 | The Bus | street + bus stop | catch the 8:00 bus | miss the big day | running for the bus, door shuts on coat, umbrella fight with wind, wrong bus | bus driver waits |
| 10 | First Day at the Gym | gym | lift as much as Ferro | Ferro laughing | treadmill fling, stuck in a machine, sweat puddle slip, mirror pose | Ferro spots him |
| 11 | The Beach Day | beach | build a sandcastle before the tide | wave flattens it | sun cream blind, crab in shorts, deckchair, ice cream drop | castle saved by a wall of friends |
| 12 | Baby Sitter | living room | keep the baby happy for an hour | baby cries for mum | nappy juggling, hide-and-seek, bottle squirt, toy avalanche | baby asleep on Bodo |
| 13 | The Cinema | cinema | watch the film in peace | tall hat blocks screen | popcorn explosion, squeaky seat, 3D glasses chaos, crying in sad scene | shares tissues with Ferro |
| 14 | Camping Night | campsite | pitch the tent before dark | sleeping in the rain | tent wrestles back, marshmallow fire, owl fright, sleeping-bag hop | stars with Lulu |
| 15 | The Train Seat | train carriage | keep the window seat | standing for 3 hours | suitcase tetris, sleeping neighbour, tunnel dark swap, ticket hunt | shares the view |
| 16 | The Bathroom Leak | bathroom | fix a drip before guests arrive | flooded flat | wrench spray, toilet roll avalanche, rubber duck boat, plunger stuck | Ferro brings a bucket |
| 17 | Swimming Lesson | swimming pool | jump off the high board | everyone watching him fail | arm-band balloon, cold-water shock, slide spin, belly flop | brave jump, applause |
| 18 | The Museum | museum | see the dinosaur without touching | alarm and guard | sneeze topples statue, fake painting swap, rope barrier slingshot | guard laughs |
| 19 | Fancy Restaurant | restaurant | impress Lulu at dinner | being thrown out | soup spoon catapult, lobster escape, napkin fire, tiny portion | they share chips outside |
| 20 | Job Interview | office | get the job | no job, no money | spinning chair, coffee spill, printer jam monster, wrong office | the boss hires him for making her laugh |
| 21 | The Waiting Room | hospital waiting room | wait for his number | missing his turn | ticket machine, magazine wrestle, sneezing chain, vending machine trap | helps an old lady first |
| 22 | The Airport | airport | catch the plane | holiday lost | suitcase too heavy, security beep strip, moving walkway, wrong gate | lands next to Lulu |
| 23 | The Fair | fairground | win the giant teddy for Lulu | Ferro wins it | hoop toss, strongman bell, dodgems, ghost train | trades his little prize for her smile |
| 24 | Spring Cleaning | living room | clean before mum visits | mum disappointed | vacuum swallows curtain, dust storm, hiding mess in cupboard, cupboard bursts | mum laughs and helps |
| 25 | The Lost Key | street + bus stop | get back into the house | locked out in the rain | window climb, letterbox fishing, chimney try, neighbour's cat-flap | key was in his hat |
| 26 | The Barbecue | garden | cook for the neighbours | burnt food, hungry guests | smoke signal, sausage chase, flaming apron, ketchup squirt | pizza delivery shared by all |
| 27 | Ice Skating | snowy street | skate with Lulu | falling in front of everyone | penguin walk, spinning out, crack in ice, frozen pose | holds Lulu's hands |
| 28 | Talent Show | cinema (stage) | win the talent show | booed off stage | magic trick fails, rabbit escape, piano lid, balloon animal pop | wins for laughs |
| 29 | Moving House | street + bus stop | move the piano upstairs | piano smashed | piano on stairs, rope pulley, sofa stuck in door, box avalanche | home-warming tea |
| 30 | Bake Sale | kitchen | sell 20 cupcakes | none sold | icing bag explosion, cupcake tower, sugar rush, wrong salt | gives the last one away |
| 31 | The Kite Contest | park | fly the highest kite | kite in a tree | tangled string, tree climb, wind gust, kite lifts him | flies two kites with a child |
| 32 | Car Wash | street + bus stop | wash Ferro's car for money | Ferro's car scratched | foam mountain, hose snake, sponge slip, windows down | Ferro tips with a smile |
| 33 | Dentist Day | hospital waiting room | brave the dentist | toothache forever | gas-giggle, chair launch, mirror tooth, lollipop | the dentist gives a sticker |
| 34 | The Library | museum (library) | read in silence | thrown out for noise | squeaky shoes, sneeze, falling bookcase domino, hiccups | reads to children |
| 35 | Rainy Day | living room | fix the leaking roof | drowned living room | bucket juggling, umbrella indoors, ladder seesaw, roof slide | rainbow tea with Lulu |
| 36 | Pet Sitter | garden | look after a goldfish | the fish missing | bowl juggle, fish in the hose, cat stare-off avoided, look-alike fish | the real fish was hiding |
| 37 | The Wedding | restaurant | carry the cake to the wedding | cake on the floor | cake on a bike, revolving door, best man ring fishing, confetti sneeze | dances with Lulu |
| 38 | Self-Checkout | supermarket | pay at the machine | trapped by alarms | unexpected item, barcode chase, bag tug-of-war, receipt scarf | a clerk shows the button |
| 39 | Beach Volleyball | beach | win the match | sand in everything | ball to face, net tangle, dive into sandcastle, sunburn pattern | team hug |
| 40 | The Photo | park | one perfect selfie | phone in the pond | duck photobomb, timer race, fountain splash, pose collapse | best photo is the messy one |
| 41 | Night Noise | living room | sleep before the big day | sleeping through it | dripping tap, ticking clock, mosquito hunt, noisy fridge | wakes up on time with Lulu's call |
| 42 | Gift Wrap | living room | wrap Lulu's present | present ruined | tape trap, paper tornado, gift wrapped with him inside | Lulu unwraps Bodo |
| 43 | Sports Day | park | win the egg-and-spoon race | last place | sack race hop, egg glue, three-legged with Ferro, tug of war | Ferro and Bodo cross together |
| 44 | Window Cleaner | office | clean the high windows | falling | rope swing, squeegee slide, pigeon fight avoided, cradle tilt | waves to office workers |
| 45 | The Diet | kitchen | no cake for a week | caught eating cake | fridge alarm, salad sorrow, jogging past bakery, midnight sneaking | shares cake with everyone |
| 46 | Lost in the Mall | supermarket | find Lulu in the mall | Lulu crying alone | escalator wrong way, mannequin mix-up, lift doors, fountain coins | reunion hug |
| 47 | The Plant | garden | grow the biggest sunflower | plant dies | watering flood, scarecrow scare, giant growth, pollen sneeze | gives sunflower to Lulu |
| 48 | Christmas Lights | snowy street | light the house for the party | blackout | tangled lights, ladder slide, roof snowman, fuse pop | whole street lights up |
| 49 | New Year's Eve | street + bus stop | reach the party by midnight | alone at midnight | stuck on stopped bus, fireworks mix-up, countdown race | midnight hug with all friends |
| 50 | Bodo's Big Day | garden | (finale) friends plan a surprise party for Bodo | Bodo thinks everyone forgot him | callbacks to the best gags of the season | surprise party with the whole cast |

## Order of work

Build the set and props an episode needs, write its JSON (copy the nearest earlier episode), add new thought pictures
in `THOUGHTS`, run `check_episode.py`, stills, full render, QA, tracker, one line in `IMPROVEMENTS.md`. Episodes
sharing a set can be made back to back but must not air back to back.
