# Writing a word pack

A pack (`vocab/seed/packs/NNNN.json`) holds about 25 English words, ready for the app: meanings in Uzbek, examples, and three pictures per meaning. The learners are Uzbek speakers at A1–B1. Read `vocab/art/GUIDE.md` (how pictures are described) and `vocab/art/CATALOG.md` (every place and prop that exists) before writing.

```json
{"words": [{"word": "borrow", "ipa": "/ˈbɒr.əʊ/", "senses": [{
  "pos": "verb", "show": "borrow", "level": "A2",
  "short": "qarzga olmoq", "full": "qarzga olmoq, vaqtincha so‘rab olmoq",
  "def": "to take and use something that belongs to someone else, and give it back later",
  "examples": [["I borrowed a pen from Ali.", "borrowed", "Men Alidan ruchka so‘rab oldim."],
               ["Can I borrow your umbrella?", "borrow", "Soyaboningizni olib tursam bo‘ladimi?"]],
  "synonyms": ["take", "use"],
  "general": {"pic": ["bg classroom", "…"], "alt": "Bola qizdan ruchka so‘rayapti.",
    "en": "Tom borrows a pen from Anna.", "hl": "borrows", "uz": "Tom Annadan ruchka so‘rab oldi.",
    "explain": "Rasmdagi vaziyat: qiz ruchkasini bolaga vaqtincha berib turibdi.",
    "clue": "Rasmga yana qarang: bola ruchkani yozib bo‘lgach qaytarib beradi. U ruchkani nima qildi?"},
  "funny": {"…": "the same keys"},
  "scene": {"pic": ["…"], "alt": "…", "story": "It is raining. Sam has no umbrella, so he asks his neighbour for one.",
    "answer": "Sam borrows an umbrella.", "hl": "borrows",
    "explain": "Sem soyabonni keyin qaytaradi, shuning uchun “borrow” mos: xuddi fildan karnay so‘ragan sichqon kabi.",
    "hint": "Yordam: bu so‘zni avval fildan karnay so‘ragan sichqon rasmi bilan o‘rgangansiz."}}]}]}
```

## The word
- `word`: exactly as given. `ipa`: British, between slashes, with syllable dots and stress (`/ˈbɒr.əʊ/`); for a grammar word the strong form.
- `show`: how the card shows it: normally the word itself; capital letter for `I`, days, months, languages, nationalities (`Monday`, `English`).
- `level`: use the given level for the first sense; another sense may be higher (A1–C1).
- `pos`: noun verb adjective adverb pronoun preposition conjunction determiner interjection phrase (also: phrasal verb, idiom). Numbers: `determiner` (three), `adjective` (third). Infinitive `to`: `preposition`.
- **Senses: only what an A1–B1 learner really meets.** Most words get ONE. Give two (three at most) only when the common meanings have clearly different Uzbek translations (`right` = to‘g‘ri / o‘ng; `book` = kitob / band qilmoq; `play` = o‘ynamoq / musiqa chalmoq). Most useful first. Never split one meaning, never add rare, technical or literary ones. Each sense costs three pictures and is learned separately, so a doubtful second sense is left out.
- `short`: the translation a good bilingual dictionary gives: one to three lowercase equivalents (`yaqqol, ayon`); verbs end in **-moq**. It must fit on a card: up to 40 characters is best. `full`: a little more: extra equivalents or a short note in brackets. For a grammar word say its job in simple words (`the` → short `(aniq artikl)`, full `aniq artikl: ma’lum, bitta narsa haqida gapirganda otdan oldin qo‘yiladi`).
- `def`: simple English (A2 words), without the word itself, no capital at the start needed.
- `examples`: two short everyday sentences (4–12 words), different from the picture sentences.
- `synonyms`: 0–6 common English words that would be ACCEPTED as an answer with this meaning. None is better than a wrong one. Never a longer explanation or an inflected form of the word.

## The three pictures
- `general`: an ordinary, realistic situation. `funny`: an absurd, exaggerated, easy-to-remember one, still about the same meaning. `scene`: a NEW situation; the learner reads `story`, sees the picture and must recall the word.
- Decide the sentence and the picture TOGETHER: the sentence describes exactly what is drawn (the same people, animals, number of things, colours, place). Choose sentences that can be drawn with the catalogue.
- `en` / `answer`: one natural sentence, 4–12 words, correct English, simple words. `hl` is the exact form in that sentence. The learner may be asked to fill the gap where `hl` stands, so the sentence plus the picture must lead to THIS word and not equally well to another.
- `hl` must stand exactly ONCE in the sentence, because the other one would give the answer away (for `as` write “She works as a cook”, not “as tall as”).
- The same word as noun and verb with one root meaning (answer, work, help): ONE sense with the more frequent part of speech; mention the other in `full`: `javob; fe’l bo‘lib kelganda: javob bermoq`. Two senses only when the pictures would really differ.
- Empty `level` in the word list: choose it yourself (A1–C1).
- `story`: one or two short sentences (up to 25 words in all) that do NOT contain the word in any form; `answer` continues it.
- `alt`: one short Uzbek sentence describing the picture.
- `explain` in general/funny: starts with `Rasmdagi vaziyat: `, one sentence, up to 20 words: how the picture shows the meaning.
- `clue`: starts with `Rasmga yana qarang: `, up to 24 words, points at the key detail and ends with a question; it must not contain the English word or its Uzbek translation.
- `explain` in scene: why the word fits, with the word in quotes “…”, and a link back to the FUNNY picture with `xuddi … kabi`.
- `hint`: `Yordam: bu so‘zni avval … rasmi bilan o‘rgangansiz.` — reminds of the funny picture without giving the word or its translation.

## Uzbek
- Natural modern literary Uzbek, Latin script, as an educated native speaker writes. Meaning for meaning, SOV order, correct case endings and possessives (`stol ustida`, not `stolning ustida ustida`). Read every sentence once more as a native speaker: if it sounds translated, rewrite it.
- Letters o‘ g‘ with ‘ (U+2018), tutuq belgisi ’ (U+2019): so‘z, g‘alaba, ma’no, e’lon. No c (except ch), no w, no Turkish letters or words, Russian words only where Uzbeks really use them (avtobus, telefon).
- No English in Uzbek texts except the word itself in quotes “…”. English names are written the Uzbek way (Tom, Anna, Sem, Jeyn, Mayk). Use common names, also Uzbek ones (Ali, Malika, Nodira, Jasur).
- Never write the words funny, general, scenario, mnemonic; name the picture by what it shows.

## Tools
```
PY vocab/seed/packs_tool.py check vocab/seed/packs/0007.json            # text rules + every picture is drawn; must end with 0 errors
PY vocab/seed/packs_tool.py sheet vocab/seed/packs/0007.json OUT time   # PNG pages OUT-1.png … (general, funny, scene side by side)
```
Warnings are advice: read them, fix the ones that are right.
