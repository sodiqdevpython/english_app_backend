# Drawing a picture with `vocab.art`

A picture ("pic") is a JSON list of lines. Each line draws one thing; later lines are drawn on top. The canvas is 800x600.
`name x y word word key=value` — (x, y) is where the thing STANDS (bottom centre), so y≈530 is the floor in front, y≈500 a bit further back.
All names of places and props are in `CATALOG.md`. Nothing else exists: an unknown name is an error (the message suggests similar names).

```json
["bg park", "tree 640 500 s=.7", "mr-elephant 640 535 worried ears s=1.1", "boy 200 540 point laugh"]
```

## Background — always the first line
`bg kitchen` · recolour: `bg plain-lilac c=mint` · plain colour: `bg #EFE8FF`. Feet at y 500–560. The left and right edges of most places already hold furniture; the action goes in the middle.

## People
`man woman boy girl baby grandpa grandma person teen` + ready roles: `doctor nurse teacher chef policeman firefighter soldier farmer builder scientist businessman businesswoman boss judge king queen prince princess knight wizard witch pirate thief astronaut artist student waiter waitress pilot mechanic athlete clown magician hero angel santa bride groom singer worker schoolgirl schoolboy dancer detective coach patient beggar mother father secretary politician reporter scout uzbek-man uzbek-woman uzbek-boy uzbek-girl bobo buvi`
Height at s=1: adult 285, child 200, baby 135. They face the viewer, right hand on the RIGHT side of the picture; `flip` mirrors (to act to the left).
Words after x y, in any order:
- **pose (legs/body)**: stand walk run jump sit sit-front sit-floor kneel crouch kick climb dance bow slump lean lean-back ride step lie sleep fall trip fly swim float. Ready mixes: wait tired write drive win pushing pulling sneaking beg propose.
- **arms**: rest wave wave2(both) point point-up point-down hips crossed think shrug cheer clap hold give offer carry lift call read eat type push pull throw pray hug cry facepalm ears gasp salute reach stop strong side both back sneak swing scratch heart belly whisper grab
- **mood**: happy laugh sad cry angry scared surprised confused bored tired sleepy sleep love disgust proud shy sick neutral thinking smug wink shout dizzy ko cool worried calm excited pain evil tongue kiss focus
- **look=** left right up down upleft upright downleft downright (where the eyes look — use it so that people look at the thing that matters)
- **clothes**: tshirt shirt suit dress coat sweater labcoat apron stripes robe pajamas sport chapan atlas vest gown armor hoodie raincoat swimwear overalls army … with `top=<colour> bottom=<colour>`; **hair**: `hair=short|side|spiky|curly|buzz|bald|sides|long|wavy|bob|bun|ponytail|pigtails|braids|afro|scarf|headscarf` or `hair=long:blonde`; colours black dark brown chestnut blonde ginger grey white
- **hat=** cap beanie chef crown tiara police hardhat fire doppi straw wizard witch santa party grad cowboy headphones knight nurse soldier pirate tophat beret bike bow flowers halo horns bandage sleepcap turban space clown (`hat=cap:red`)
- **extras**: glasses beard mustache bag(backpack) cape mask robber stetho nose(red) wings skirt fat thin tall freckles facemask earrings scar
- **holding**: `hold=cup` puts a prop in the right hand (`hold=cup:red*1.3@20` = colour, size, rotation); `hold2=` in the other hand. With arms hold / carry / lift / read / both / offer the thing is held by BOTH hands. `hold=box carry`, `hold=trophy lift happy`, `hold=phone call`, `hold=apple eat`, `hold=flower give`.
- `skin=1..5`, `key=anna` (same key = the same looking person), `s=` size, `r=` turn, `up=` lift above the ground, `seat=` seat height for sit (chair/sofa 72–80, stool ~70), `lean=` degrees, `rh=x,y`/`lh=x,y` exact hand place (unit = arm length, from the neck: 1,0 = straight out to the side, 0,-1 = straight up).
Sitting: draw the seat first, then the person on the same x and y: `"chair 300 530", "man 300 530 sit read"`. A desk/table in front goes AFTER the person: `"office-chair 380 520", "woman 380 520 sit type", "desk 470 540"`. A sleeping person in a bed: `man 400 530 sleep up=70`.

## Animals
On four legs, facing right (`flip` = left): `cat dog bear polar-bear panda rabbit mouse elephant lion tiger fox wolf cow bull horse donkey zebra giraffe camel deer sheep goat pig hippo` + pose `stand walk run sit sleep lie jump eat` + mood, look=, hat=, hold= (in the mouth), c= colour, s=.
As a funny person on two legs with ALL poses, arms, moods, clothes, hats and hold=: `mr-cat mr-elephant mr-bear …` (any animal above and also `mr-monkey mr-frog mr-koala mr-chicken mr-duck mr-owl mr-penguin`). About 215 tall. Sitting: `seat=80`. Small animals (birds, fish, insects, snake…) are props.

## Props
`cake 400 420 s=1.5` — natural size is in CATALOG.md. Keys: `s=` scale (or `w=`/`h=` target width/height), `r=` rotation, `flip`, `o=` opacity, `c= c2= c3=` colours, `n=5 dx=70 dy=0` repeats, `ns` no shadow, `sh` add a shadow. Things ON a table need y = table top (a table at y=530 has its top at about y=410: check the height in the catalogue).

## Effects and signs
`say x y item=apple+cup to=x,y w=170` speech bubble with props inside (no words!) · `think x y item=mr-cat w=200 to=x,y` thought cloud · `say … lines` / `dots` for talk without a topic · `arrow x1 y1 x2 y2 c=red w=12 bend=40 dash` · `line x1 y1 x2 y2 c= w= dash` · `circle x y w=120 c=red line=10 dash|fill` · `rect x y w h c=` (x,y = top-left) · `glow x y w=220` · `rays x y r0=60 r1=90` · `speed x y` (lines behind a runner; put at the back of the body, `flip` for the other way) · `impact x y` · `sparkles hearts notes confetti drops leaves stars-fx dustcloud bills` (x y s= n= c=) · `zzz x y` · `anger x y` · `steam x y` · `rain` / `snowing` (whole picture or x y w h) · `crowd x y n=8 w=500 s=.7 who=man+woman cheer` · `number x y v=7 s=2` (ONLY for words about numbers, time, dates) · `dim o=.35`.
Split picture (compare, before/after, opposite): two or three dict lines, each with its own background; inside, coordinates are the full 800x600 but only the middle is visible: **left/right panels show x 202–598** (keep whole people and props at x 280–520, one or two figures per panel), top/bottom show y 152–448 (stand people at y≈430, s≤.9), l3/m3/r3 show x 270–530 (one figure at x=400), tl tr bl br show everything, small:
`[{"panel":"left","items":["bg …", …]}, {"panel":"right","items":[…]}]` — panels: left right / top bottom / tl tr bl br / l3 m3 r3 (l3 m3 r3 show x 270–530).
Colours: red coral orange amber yellow gold cream peach lime green mint forest teal sky blue navy periwinkle purple violet lilac pink magenta brown wood tan beige grey silver charcoal black white ivory maroon olive, or #RRGGBB.
Raw SVG (rare, for a missing detail): a line that starts with `<`, e.g. `<path d="M100 200h50" stroke="#2C2844" stroke-width="6"/>`; allowed: g rect circle ellipse line polyline polygon path, no text.

## Tested settings (they save you a redraw)
- **A big thing in the hand covers the face by default.** Set the hand: clipboard, map `rh=.85,.7` · umbrella `wave hold=umbrella` or `rh=.6,0` · bouquet `rh=1.05,.75` · magnifier `rh=1.1,.3` · open book `hold=book-open*.8 rh=.25,.75 lh=-.25,.75` · phone `hold=phone*.8 rh=.68,-.2` · one thing in each hand `rh=.95,.15 lh=-.95,.15` (not `strong`) · tray `hold hold=tray`, then the food on it by coordinates. Two-hand `hold`/`carry`: things up to about *1.2.
- **Animals (`mr-…`) have short arms**: with `lift` a box or trophy hides the face — put the thing beside them or use `rh=`. With `cheer`/`strong` a mouse's hands go behind its ears. `gasp` hides the mouth; for fear `ears` or plain `scared` is clearer.
- **Poses that are not moods**: `tired`, `wait`, `write`, `drive` change the whole pose. "run tired" is NOT a runner: write `run worried`. `back` = hands behind the back; nobody can be seen from behind, so place people beside a screen or board and let them point at it.
- **Backgrounds already contain things**; do not add a second one: `living-room` a TV, `bedroom` a bed, `classroom` a board (x 205–590, y 80–278), `lab` a wall chart, `hills-soft`, `field`, `sea` a sun, `night` a moon. Need your own? Use `room` or a plain background.
- **Clocks cannot be set** (`alarm-clock` shows 4:00). When the time matters: `circle 400 200 w=170 c=white fill`, `circle 400 200 w=170 c=blue line=12`, then two `line`s for the hands; or `clock-early`, `clock-late`, `clock-half`, `clock-arrow`.
- `nest` always has eggs and hides what is behind it. `cake` has cherries. `playing-cards` shows three cards. Look at an unknown prop on your first sheet before you build on it.
- `think … item=<person>` draws the person tiny: use an empty `think`, then the person on top of it with `ns`.
- `no-sign` = red "forbidden" ring that you can put over a thing. A picket sign = `line` + `rect`. `crowd` n≤5 with one or two roles (the picture must stay under the size limit).
- `mr-panda` comes out almost white: use `panda` (on four legs) or another animal. Giraffe s≤1.35, otherwise the head is cut.
- Skin, hair and clothes are random per picture: set `skin= hair= top=` (or the same `key=`) when it is one person in several panels, or a family.

## What makes a good picture
1. **One idea, seen in one second.** The picture alone must suggest the meaning. Ask: "If I hide the sentence, would someone guess the word?" For an abstract or grammar word show the SITUATION of the sentence with clear contrast (size, number, direction, before/after panels, arrow, circle around the important thing).
2. **Big main figures.** The main person at s=1–1.25 (animals s=1.1–1.6), near the centre, faces between y 180 and 400. Never tiny people in an empty room. Scale small objects that matter up: a key in the story can be s=1.6–2.5.
3. **They interact.** People look at (`look=`), point at, hold or react to the important thing. Give everyone a fitting mood. Moods and poses must match the sentence.
4. **3–8 things** plus the background. No clutter, no decoration that confuses. Nothing important covered, no faces cut by the edge or hidden behind other things. Keep people at least 130 apart (or in front of each other on purpose: further back = smaller and higher y value earlier in the list).
5. **Physics.** Signs (`zzz`, `say`, hearts, arrows) never cover a face. A held thing must not hide the face or the other person. Things stand on the floor or on a table, not in the air; the seat is under the sitting person; the held thing fits the hand.
6. **Variety.** Different places, people, animals and compositions from word to word. Not every funny picture is an elephant.
7. No blood, gore, weapons pointed at people, sexual, religious-offensive or political content, no real people, brands or flags of countries (except uzbek-flag).
