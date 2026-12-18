"""Valentine's section: hub, online game, three printable escape rooms and a treasure hunt clues page."""
from layout import page, faq_html, faq_schema, spec_table, byline, kit_box, DOMAIN, PERSON_ID

UPDATED = "18 December 2026"
ISO = "2026-12-18"
BMC = '<a class="bmc" href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a>'
THEME = """<style>
:root{--pine:#4a0e2a;--pine-2:#33091d;--berry:#d4243e;--berry-2:#a8102e;--cream:#fff4f6;--line:#f0d4dc}
.v-hero{background:linear-gradient(135deg,#fff0f4,#ffe1ea);border:1px solid var(--line);border-radius:20px;padding:22px 24px;margin:18px 0}
.v-cards{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:18px 0}
.v-card{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
.v-card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(138,21,56,.12)}
.v-card .ic{font-size:2rem}.v-card h3{margin:6px 0 4px;color:#8a1538}.v-card p{margin:0;font-size:.95rem;color:var(--muted)}
.v-card .tags{margin-top:8px;font-size:.8rem;color:#8a1538;font-weight:700}
.mirror-text{display:inline-block;transform:scaleX(-1);font:700 1.25rem var(--sans);letter-spacing:.06em}
.cipher{font:700 1.3rem var(--mono,ui-monospace,monospace);letter-spacing:.18em;background:#fff4f6;border:1px dashed #e8a0b4;border-radius:10px;padding:10px 12px;word-break:break-word}
.emoji-grid{font-size:1.9rem;line-height:1.5;letter-spacing:.12em;text-align:center}
.beads{font-size:1.8rem;letter-spacing:.08em;text-align:center}
.keytable{border-collapse:collapse;margin:8px auto}.keytable td{border:1px solid var(--line);padding:4px 10px;text-align:center}
.riddle{font-family:var(--serif);font-size:1.15rem;line-height:1.6;white-space:pre-line}
</style>"""

def bl(d=UPDATED):
    return byline().replace("22 November 2026", d)


def caesar(text, k):
    return "".join(chr((ord(c) - 65 + k) % 26 + 65) if c.isalpha() else c for c in text.upper())


# ---------------------------------------------------------------- printable template
def vprintable(*, slug, name, h1, title, description, answer, spec, story, cards, finale, faq, ages_min, players,
               minutes, kit="valentine", extra_sections="", easier="", harder="", related=(), audience=""):
    path = f"valentines/{slug}/"
    cards_html = "".join(
        f'<article class="clue-card"><div class="num">Card {i+1}</div><h3>{c["title"]}</h3>'
        f'<p><em>{c["intro"]}</em></p>{c["html"]}<p class="hide-where no-print">💘 Host: {c["hide"]}</p></article>'
        for i, c in enumerate(cards))
    cards_html += (f'<article class="clue-card"><div class="num">Final card</div><h3>{finale["title"]}</h3>{finale["html"]}'
                   f'<p class="hide-where no-print">💘 Host: {finale["hide"]}</p></article>')
    key_rows = "".join(f"<tr><td>Card {i+1}</td><td><strong>{c['answer']}</strong></td><td>{c['explain']}</td></tr>" for i, c in enumerate(cards))
    breakdown = "".join(f"<li><strong>{c['title']}:</strong> {c.get('type', '')}</li>" for c in cards)
    rel = "".join(f'<li><a href="../../{p}">{n}</a>{": " + d if d else ""}</li>' for n, p, d in related)
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Valentine’s · Printable · Free{(' · ' + audience) if audience else ''}</p>
<h1>{h1}</h1>
{bl()}
<p class="answer">{answer}</p>
{spec_table(spec)}
<div class="btn-row no-print"><button class="btn" data-print>Print the clue cards</button><a class="btn ghost" href="#answer-key">Answer key</a></div>
<p class="no-print" style="font-size:.92rem;margin:6px 0 0">Free to print. If it made your Valentine’s Day: {BMC}</p>
<p id="print-note" class="callout no-print" hidden>If nothing happened, press <strong>Ctrl + P</strong> (Windows) or <strong>⌘ + P</strong> (Mac). Each card prints on its own page; host notes don’t print.</p>
<div class="no-print" id="guide">
<h2>The story</h2>
<p>{story}</p>
<h2>What’s in the game</h2>
<ol>{breakdown}</ol>
<h2>How to set it up</h2>
<ol class="steps">
<li>Print the cards below. Each card prints on its own sheet and the host notes are left off.</li>
<li>Hide each card in the place shown in its host note and in the answer key. Start from the last card and work backwards.</li>
<li>{finale['setup']}</li>
<li>Start a timer if you like, and hand over Card 1.</li>
</ol>
{kit_box(kit, "Make it feel special")}
{extra_sections}
<h2>The clue cards</h2>
</div>
<div class="print-only"><h1>{name}</h1><p>christmasescaperoom.co.uk · free printable Valentine’s escape room</p></div>
{cards_html}
<section id="answer-key" class="no-print">
<h2>Answer key</h2>
<table class="compare"><thead><tr><th>Card</th><th>Answer</th><th>How it works</th></tr></thead><tbody>{key_rows}</tbody></table>
<h3>Make it easier or harder</h3>
<ul><li><strong>Easier:</strong> {easier}</li><li><strong>Harder:</strong> {harder}</li></ul>
</section>
<div class="no-print">
{faq_html(faq)}
<h2>More Valentine’s games</h2>
<ul>{rel}</ul>
</div>
</div>"""
    schema = {"@type": ["Game", "CreativeWork"], "name": name, "url": DOMAIN + "/" + path, "description": description,
              "isAccessibleForFree": True, "inLanguage": "en-GB", "typicalAgeRange": f"{ages_min}-",
              "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": players[0], "maxValue": players[1]},
              "timeRequired": f"PT{minutes}M", "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"},
              "image": f"{DOMAIN}/assets/og/{slug}.png", "datePublished": ISO, "dateModified": ISO}
    page(path, title, description, body, crumbs=[("Valentine’s", "valentines/"), (name, path)],
         schema=[schema, faq_schema(faq)], active="Valentine’s", extra_head=THEME, og_image=f"assets/og/{slug}.png")


REL_ALL = [("Cupid’s Heart Lock", "valentines/cupids-heart-lock/", "free online Valentine’s escape room"),
           ("Valentine’s escape room for couples", "valentines/escape-room-for-couples/", "printable date-night game"),
           ("Valentine’s escape room for kids", "valentines/escape-room-for-kids/", "printable, home or classroom"),
           ("Galentine’s escape room", "valentines/galentines-escape-room/", "party game for friends"),
           ("Valentine’s treasure hunt clues", "valentines/treasure-hunt-clues/", "printable rhyming riddles")]


def rel_except(path):
    return [r for r in REL_ALL if r[1] != path]


# ---------------------------------------------------------------- couples
def couples():
    c1_plain = "WELL DONE MY LOVE. YOUR NEXT CLUE IS WAITING IN THE FRIDGE."
    c1 = caesar(c1_plain, 3)
    assert caesar(c1, 23) == c1_plain
    mirror = "YOUR LAST CLUE IS HIDING IN YOUR SHOES."
    cards = [
        dict(title="A love letter in code", type="Caesar cipher (every letter moved 3 places)",
             intro="Someone has written you a secret love letter… but every letter has moved three places along the alphabet.",
             html=f'<p class="cipher">{c1}</p><p>To decode it, move every letter <strong>back</strong> three places: D becomes A, E becomes B, A becomes X.</p>'
                  '<p style="font-size:.95rem">A B C D E F G H I J K L M N O P Q R S T U V W X Y Z</p>',
             hide="Hand this card to your Valentine to start the game.", answer="FRIDGE",
             explain=f"Shift each letter back 3: {c1_plain}"),
        dict(title="Scrambled hearts", type="Anagram",
             intro="These hearts have got themselves in a muddle. Put the letters in the right order to find where Card 3 is hidden.",
             html='<p class="emoji-grid">💗R 💗O 💗R 💗R 💗I 💗M</p><p>Hint: you look into it every morning.</p>',
             hide="Put this card in the fridge (in a sandwich bag, propped against the milk).", answer="MIRROR",
             explain="R-O-R-R-I-M unscrambles to MIRROR."),
        dict(title="Read it backwards", type="Mirror writing",
             intro="This message only makes sense if you hold it up to a mirror. Good thing you’re standing next to one!",
             html=f'<p style="text-align:center"><span class="mirror-text">{mirror}</span></p>',
             hide="Tape this card beside the bathroom or bedroom mirror. They hold it up to the mirror to read it.", answer="SHOES",
             explain=f"In the mirror it reads: {mirror.capitalize()}"),
        dict(title="The final riddle", type="Riddle and a date code",
             intro="Almost there, my darling. One riddle and one very famous date stand between you and your present.",
             html='<p class="riddle">I have two hands but can’t hold yours,\nA face, but cannot kiss.\nI tick along through all our days.\nYour present’s next to this.</p>'
                  '<p><strong>The lock code:</strong> the date of Valentine’s Day, written as four digits, day first then month (DD MM).</p>',
             hide="Tuck this card inside one of their shoes by the front door.", answer="CLOCK · code 1402",
             explain="A clock has hands and a face. 14 February written day-month is 14 02, so the code is 1402."),
    ]
    finale = dict(title="You found the key to my heart",
                  html='<p class="riddle">You cracked the code and found your way.\nHappy Valentine’s Day!</p><p>Write your own message here before you hide this card:</p><p style="border-bottom:1px solid #ccc;height:1.6em"></p><p style="border-bottom:1px solid #ccc;height:1.6em"></p>',
                  hide="Put this card inside the gift box, next to your present.",
                  setup="Put your present and the final card in a box or bag next to a clock, and lock it with a 4-digit padlock set to <strong>1402</strong>. No padlock? Seal it in an envelope marked “Code: _ _ _ _” and only hand it over for the right code.")
    faq = [
        ("Is there a free Valentine’s escape room for couples?", "Yes. The Key to My Heart is a free printable Valentine’s escape room for couples. One partner hides four clue cards and a present around the house, and the other solves a love-letter code, an anagram, mirror writing and a riddle to find the gift. It takes 20–40 minutes."),
        ("Can we both play, rather than one of us hosting?", "Yes. Ask a friend or family member to print and hide the cards, then play together. Or play Cupid’s Heart Lock, our free online Valentine’s escape room, side by side on one screen."),
        ("Do I need a padlock?", "No. A 4-digit padlock on a box makes the ending feel real, but you can seal the present in an envelope marked “Code: _ _ _ _” and only hand it over when they say 1402."),
        ("Can I change the hiding places?", "Yes. Card 1’s message and Card 2’s anagram point to the fridge and the mirror, so keep those, but Card 3 can go in any shoe, coat pocket or bag, and the present can sit beside any clock, including a bedside alarm clock."),
        ("Is it suitable as a date night at home?", "Yes. It works well as the start of a night in: finish the escape room, open the present, then carry on with dinner or a film. Add candles and music to set the mood."),
    ]
    vprintable(slug="escape-room-for-couples", name="The Key to My Heart",
               h1="The Key to My Heart: free Valentine’s escape room for couples",
               title="Valentine’s Escape Room for Couples – Free Printable",
               description="Free printable Valentine’s escape room for couples. Hide 4 clue cards and a present, then let your partner crack the code. 20–40 minutes, answer key included.",
               answer="The Key to My Heart is a free printable Valentine’s escape room for couples. One partner hides four clue cards and a present around the home, and the other follows a coded love letter, a scrambled-hearts anagram, a mirror message and a riddle to find the present, which is locked with the code 1402. It takes 20–40 minutes and needs no special props.",
               spec=[("Players", "2 (one hides, one solves), or 2–4 with a friend as host"), ("Ages", "16+ (date night), but family-friendly"), ("Time", "20–40 minutes"),
                     ("Set-up", "10 minutes"), ("You need", "Printer, a present, a box or envelope, optional 4-digit padlock"), ("Puzzles", "4 + a locked present")],
               story="It’s Valentine’s Day and your sweetheart has hidden a present somewhere in the house. A secret love letter is the first clue. Follow it through the kitchen, past the mirror and into the hallway to unlock the key to their heart.",
               cards=cards, finale=finale, faq=faq, ages_min=16, players=(2, 4), minutes=40, audience="Couples",
               easier="Tell them the hiding place for Card 3 if they get stuck on the mirror writing, and write the alphabet backwards on Card 1.",
               harder="Don’t tell them the shift on Card 1, and add a fifth card of your own with a question only they can answer, like the date of your first date.",
               extra_sections="<h2>Make it personal</h2><ul><li>Add a photo of the two of you to the final card.</li><li>Swap the present for a voucher for a date you’ll plan together.</li><li>Change the riddle on Card 4 to point at a place that means something to you.</li></ul>",
               related=rel_except("valentines/escape-room-for-couples/"))


# ---------------------------------------------------------------- kids
def kids():
    grid = "💘🌹💗💌🌹💘💗🍫💌💗🌹💗"
    arrows = grid.count("💘")
    assert arrows == 2
    cards = [
        dict(title="Muddled-up word", type="Unscramble a word",
             intro="Oh no! Cupid dropped his arrows and locked the class Valentine’s cards in a box. Can you help him find the code?",
             html='<p>Put these heart letters in the right order to find where Card 2 is hidden:</p><p class="emoji-grid">❤️K ❤️O ❤️O ❤️B</p><p>Clue: you read me!</p>',
             hide="Hand this card to the children to start.", answer="BOOK", explain="K-O-O-B unscrambles to BOOK."),
        dict(title="Count Cupid’s arrows", type="Counting and a riddle",
             intro="Cupid’s arrows look like this: 💘. How many can you find?",
             html=f'<p class="emoji-grid">{grid}</p><p><strong>Remember this number!</strong> It is the first number of the code.</p>'
                  '<p class="riddle">I have four legs but cannot walk,\nI have a back but cannot talk.\nYou sit on me all day at school.\nLook underneath me, that’s the rule!</p>',
             hide="Put this card inside a picture book on the shelf.", answer="2 · CHAIR",
             explain="There are 2 arrow hearts (💘). The riddle is a chair."),
        dict(title="Cupid’s sums", type="Picture maths",
             intro="Each picture stands for a number. Work out what one heart is worth.",
             html='<p class="emoji-grid">💗 + 💗 = 2</p><p class="emoji-grid">💗 = ?</p><p><strong>Remember this number too!</strong> It is the second number of the code.</p>'
                  '<p class="riddle">I’m made of glass, I let in the sun,\nYou can look through me at everyone.\nGo and check beside my pane,\nYour last clue’s waiting there again!</p>',
             hide="Tape this card under a chair.", answer="1 · WINDOW", explain="Two hearts make 2, so one heart is 1. The riddle is a window."),
        dict(title="What comes next?", type="Number pattern",
             intro="Look at the pattern on the hearts. What number comes next?",
             html='<p class="emoji-grid">💗1 💗2 💗3 💗?</p><p>That is the third number of the code.</p>'
                  '<p><strong>Now open Cupid’s box!</strong> Use your three numbers in order: first, second, third.</p>',
             hide="Stick this card on a window.", answer="4 · code 214",
             explain="1, 2, 3, 4. The code is 2-1-4, which is how Americans write 14 February (2/14)."),
    ]
    finale = dict(title="You found Cupid’s arrows!",
                  html='<p class="riddle">Roses are red, violets are blue,\nYou cracked Cupid’s code, and he’s grateful to you!</p><p>Happy Valentine’s Day! 💘</p>',
                  hide="Put this card in the locked box with the treats or Valentine’s cards.",
                  setup="Put treats or the class Valentine’s cards in a box with a 3-digit lock set to <strong>214</strong>, or in an envelope marked “Code: _ _ _”.")
    faq = [
        ("Is there a free Valentine’s escape room for kids?", "Yes. Cupid’s Lost Arrows is a free printable Valentine’s escape room for children aged 5 to 9. They unscramble a word, count hearts, solve picture maths and finish a number pattern to open Cupid’s box with the code 214."),
        ("Does it work in a classroom?", "Yes. It was written with KS1 and lower KS2 classrooms in mind: the hiding places are a book, a chair and a window, which every classroom has. For a whole class, print one set per group of 4–6 and use different colours of paper so groups don’t take each other’s cards."),
        ("What age is it for?", "Ages 5 to 9. Five- and six-year-olds will need an adult to read the riddles; seven- to nine-year-olds can usually play on their own in 15–25 minutes."),
        ("What skills does it practise?", "Reading and unscrambling a word, counting, simple addition, number patterns and reading riddles. It fits nicely into a maths or English lesson in the week of Valentine’s Day."),
        ("Why is the code 214?", "Valentine’s Day is 14 February, which is written 2/14 in the USA. It’s a fun fact to share once the box is open."),
    ]
    vprintable(slug="escape-room-for-kids", name="Cupid’s Lost Arrows",
               h1="Cupid’s Lost Arrows: free Valentine’s escape room for kids",
               title="Valentine’s Escape Room for Kids – Free Printable",
               description="Free printable Valentine’s escape room for kids aged 5–9, for home or the classroom. 4 clue cards, counting and picture maths, code 214. Answer key included.",
               answer="Cupid’s Lost Arrows is a free printable Valentine’s escape room for children aged 5 to 9, at home or in a KS1 or KS2 classroom. Players unscramble a word, count Cupid’s arrows, solve picture maths and finish a number pattern to open Cupid’s box with the code 214. It takes 15–25 minutes.",
               spec=[("Players", "1–6 per set (print one set per group)"), ("Ages", "5–9 (KS1 and lower KS2)"), ("Time", "15–25 minutes"),
                     ("Set-up", "5 minutes"), ("You need", "Printer, a box or envelope, treats or Valentine’s cards, optional 3-digit lock"), ("Puzzles", "4 + a locked box")],
               story="Cupid was flying over the school when he dropped his arrows, and now the Valentine’s cards are locked in his box! Follow his clues around the room to find the three numbers that open it.",
               cards=cards, finale=finale, faq=faq, ages_min=5, players=(1, 6), minutes=25, kit="valentine_kids", audience="Kids & classroom",
               easier="Read the riddles aloud and let children point to the answer. For the youngest, skip the riddles and hand each card over in turn.",
               harder="For ages 8–9, replace Cupid’s sums with 💗 + 💗 + 💗 = 12 and use a code of 2-4-4, or add a time limit of 15 minutes.",
               extra_sections="<h2>Using it in the classroom</h2><ul><li>Split the class into groups of 4–6 and give each group a different colour set of cards.</li><li>Hide the sets in different books, chairs and windows so groups don’t follow each other.</li><li>Finish by sharing the fun fact about 2/14 and handing out the class Valentine’s cards.</li></ul>",
               related=rel_except("valentines/escape-room-for-kids/"))


# ---------------------------------------------------------------- galentine's
def galentines():
    key = {"🔴": "S", "🟡": "O", "🟢": "F", "🔵": "A", "🟣": "R", "🟠": "E", "⚪": "T", "🟤": "N"}
    beads = ["🔴", "🟡", "🟢", "🔵"]
    bracelet = "".join(beads)
    assert "".join(key[b] for b in beads) == "SOFA"
    hidden_words = ["CHECK", "THE", "KETTLE"]
    gossip_words = ["Gosh,", "darling,", "check", "out", "this", "the", "latest", "tea:", "kettle", "gossip!"]
    third = [gossip_words[i] for i in range(2, len(gossip_words), 3)]
    assert [w.strip(",:!").upper() for w in third] == hidden_words
    acro = [("Your bestie is your best ______", "FRIEND"), ("The flowers people send on 14 February", "ROSES"),
            ("What clinks in a glass with gin and tonic", "ICE"), ("The opposite of night", "DAY"),
            ("Sparkly craft stuff that gets everywhere", "GLITTER"), ("A little picture you add to a text, like 😂", "EMOJI")]
    assert "".join(a[1][0] for a in acro) == "FRIDGE"
    # seat logic: brute force for uniqueness
    import itertools
    sols = []
    for perm in itertools.permutations(["Ava", "Bea", "Cleo", "Dee"]):
        seat = {n: i + 1 for i, n in enumerate(perm)}
        if seat["Ava"] in (1, 4): continue
        if seat["Dee"] != seat["Ava"] + 1: continue
        if seat["Cleo"] == 1: continue
        if abs(seat["Bea"] - seat["Cleo"]) == 1: continue
        sols.append(seat)
    assert len(sols) == 1 and "".join(str(sols[0][n]) for n in ["Ava", "Bea", "Cleo", "Dee"]) == "2143"
    keyrows = "".join(f"<td>{k}</td>" for k in key) + "</tr><tr>" + "".join(f"<td>{v}</td>" for v in key.values())
    cards = [
        dict(title="The friendship bracelet", type="Colour code",
             intro="Your besties left you a friendship bracelet. Each bead stands for a letter.",
             html=f'<p class="beads">{bracelet}</p><table class="keytable"><tr>{keyrows}</tr></table><p>Spell out the bracelet to find where Card 2 is hidden.</p>',
             hide="Hand this card to the group to start.", answer="SOFA", explain="Red S, yellow O, green F, blue A spells SOFA."),
        dict(title="The gossip column", type="Hidden message (every third word)",
             intro="Read between the lines. Start with the third word, then read every third word after it.",
             html=f'<p class="riddle">“{" ".join(gossip_words)}”</p>',
             hide="Tuck this card down the back of the sofa cushions.", answer="KETTLE", explain="The 3rd, 6th and 9th words are: check, the, kettle."),
        dict(title="Galentine’s quiz", type="Acrostic quiz",
             intro="Answer the questions, then read the first letters downwards to find the next hiding place.",
             html="<ol>" + "".join(f"<li>{q} ({len(a)} letters): ______</li>" for q, a in acro) + "</ol>",
             hide="Put this card under the kettle (unplugged!) or beside it.", answer="FRIDGE",
             explain="FRIEND, ROSES, ICE, DAY, GLITTER, EMOJI. The first letters spell FRIDGE."),
        dict(title="Who sat where?", type="Logic puzzle",
             intro="Four friends sat on a bench in seats 1 to 4, from left to right. Use the clues to work out who sat where.",
             html="<ul><li>Ava wasn’t at either end.</li><li>Dee sat directly to the right of Ava.</li><li>Cleo wasn’t in seat 1.</li><li>Bea and Cleo didn’t sit next to each other.</li></ul>"
                  "<p><strong>The lock code</strong> is the seat numbers of Ava, Bea, Cleo and Dee, in that order.</p>",
             hide="Put this card in the fridge, next to the bubbly.", answer="2143",
             explain="Ava must be in seat 2 or 3 with Dee to her right. If Ava is in 3, Cleo would have to sit next to Bea, so Ava is in 2, Dee in 3, Bea in 1 and Cleo in 4: code 2143."),
    ]
    finale = dict(title="Happy Galentine’s Day!",
                  html='<p class="riddle">Friends are the chocolates in the box of life.\nCheers to you, my lovely lot! 🥂</p>',
                  hide="Put this card in the locked box with the treats.",
                  setup="Lock the treats (chocolates, face masks or a bottle of bubbly) in a box with a 4-digit padlock set to <strong>2143</strong>, or put them in a bag marked “Code: _ _ _ _”.")
    faq = [
        ("What is a good Galentine’s Day game?", "A Galentine’s escape room is a great one: everyone works together, it gets people laughing, and there’s a treat at the end. Our free printable takes 30–45 minutes and needs only a printer and a box of goodies."),
        ("How many people can play?", "It works best with 3 to 8 friends. With a bigger group, print two sets and race in two teams."),
        ("When is Galentine’s Day?", "Galentine’s Day is usually celebrated on 13 February, the day before Valentine’s Day, though plenty of friends celebrate on the nearest weekend."),
        ("Can the host play too?", "The host knows the answers, so it’s more fun if they hide the cards and play host with the drinks. If everyone wants to play, ask a partner or flatmate to hide the cards."),
        ("Is it suitable for teenagers?", "Yes. Swap the bubbly for sweets or face masks and it works well for a teen sleepover."),
    ]
    vprintable(slug="galentines-escape-room", name="The Galentine’s Heist",
               h1="The Galentine’s Heist: free printable escape room for friends",
               title="Galentine’s Escape Room Game – Free Printable for Friends",
               description="Free printable Galentine’s escape room for 3–8 friends. Crack a bead code, a gossip column, a quiz and a logic puzzle to unlock the treats. 30–45 minutes.",
               answer="The Galentine’s Heist is a free printable escape room for a Galentine’s night in with 3 to 8 friends. Teams crack a friendship-bracelet code, find a message hidden in a gossip column, solve an acrostic quiz and work out a seating logic puzzle to unlock the treats with the code 2143. It takes 30–45 minutes.",
               spec=[("Players", "3–8 friends"), ("Ages", "16+ (works for teens with sweets instead of bubbly)"), ("Time", "30–45 minutes"),
                     ("Set-up", "10 minutes"), ("You need", "Printer, a box of treats, optional 4-digit padlock"), ("Puzzles", "4 + a locked box")],
               story="Someone has locked the Galentine’s treats in a box and left a trail of clues around the flat. Follow the friendship bracelet, read between the lines of the gossip column and crack the final logic puzzle before the bubbly gets warm.",
               cards=cards, finale=finale, faq=faq, ages_min=16, players=(3, 8), minutes=45, audience="Friends",
               easier="Fill in the first letter of each quiz answer on Card 3, and add “Bea sat in seat 1” to the logic puzzle.",
               harder="Cut the bead key off Card 1 and hide it separately, and give the group 30 minutes with the timer on.",
               related=rel_except("valentines/galentines-escape-room/"))


# ---------------------------------------------------------------- treasure hunt clues
KID_CLUES = [
    ("Fridge", "I’m cold inside but full of treats,\nI keep the milk and things you eat.\nOpen my door, but don’t be slow:\nyour next clue’s waiting, off you go!"),
    ("Bath", "I fill with water, warm and deep,\nwith bubbles piled up in a heap.\nTake a peek, but don’t get wet:\nyour next clue’s here, the best one yet!"),
    ("Shoes by the door", "We come in pairs, a left and right,\nwe walk you round from morning till night.\nLook inside us, near your toes:\na clue is hiding, so it goes!"),
    ("Pillow", "At night you rest your sleepy head\non me, upon your cosy bed.\nLift me up and you will see\nanother clue from Cupid and me!"),
    ("Bookshelf", "I’m full of tales of kings and stars,\nof dragons, ships and racing cars.\nLook along my shelves with care:\nyour next clue’s tucked in somewhere there!"),
    ("Washing machine", "I spin and spin but never get dizzy,\non washing day I’m very busy.\nLook inside my round glass door\nto find a clue and so much more!"),
    ("Sofa cushions", "You sit on me to watch TV,\nyou curl up here with your family.\nCheck under my cushions, nice and slow:\nthere’s a clue down there, you know!"),
    ("Toy box", "I hold your teddies, cars and balls,\nyour building blocks and tiny dolls.\nHave a rummage, have a look:\nthere’s a clue in every nook!"),
    ("Toothbrush cup", "I help to keep your smile so bright,\nyou use me morning and at night.\nLook beside me by the sink:\nyour next clue’s closer than you think!"),
    ("Under the kitchen table (prize)", "You’ve followed every clue so well,\nnow here’s the place where treasures dwell.\nLook where we sit to eat our tea:\nunder the table, a gift from me!"),
]
PARTNER_CLUES = [
    ("Kettle", "Before you’re fully out of bed,\nI help clear the fog in your head.\nFill me up and flick my switch:\nyour next clue’s here, without a hitch."),
    ("Wardrobe", "I keep your shirts and favourite dress,\nand hide the clothes that make a mess.\nOpen my doors and have a look:\nyour clue is hanging on a hook."),
    ("Coat pocket", "When it’s cold and you go out,\nI keep you warm, there is no doubt.\nSlip your hand inside my pocket:\nyour next clue’s there, as quick as a rocket."),
    ("Bathroom mirror", "Every day you look at me,\nand I see the face I love to see.\nCheck my reflection, have a peer:\nyour next clue is waiting here."),
    ("Wine glasses", "We clink together when we cheer,\nwe come out when the weekend’s here.\nFind us in the cupboard high:\na clue is waiting, don’t be shy."),
    ("Car (glovebox)", "I take you to work and back each day,\nI took us on our first holiday.\nOpen my glovebox, take a look:\nyour next clue’s tucked inside, my love."),
    ("Your side of the bed", "It’s where you dream and where you snore,\n(and steal the duvet, that’s for sure!).\nLook under your pillow, my sweet:\nyour next clue’s waiting, nice and neat."),
    ("Where we first said “I love you” (prize)", "You’ve followed every clue so far,\nyou clever, gorgeous, shining star.\nYour gift is waiting, as it should,\nwhere we first said “I love you” (or the sofa will do!)."),
]


def treasure_hunt():
    path = "valentines/treasure-hunt-clues/"
    def cards(clues, label):
        return "".join(f'<article class="clue-card"><div class="num">{label} clue {i+1}</div><p class="riddle">{t}</p>'
                       f'<p class="hide-where no-print">💘 Hide this clue at the place before. It leads to: <strong>{loc}</strong></p></article>'
                       for i, (loc, t) in enumerate(clues))
    order_k = "".join(f"<li>{loc}</li>" for loc, _ in KID_CLUES)
    order_p = "".join(f"<li>{loc}</li>" for loc, _ in PARTNER_CLUES)
    faq = [
        ("How do you set up a Valentine’s treasure hunt?", "Print the clue cards, then work backwards: put the prize in the final hiding place, hide the last clue where the one before it points, and so on. Keep the first clue and hand it over to start. Each clue rhymes and points to the next hiding place."),
        ("How many clues should a Valentine’s scavenger hunt have?", "Six to ten clues is ideal. It takes 15–30 minutes, which is long enough to be exciting without anyone losing interest. You can use any of the clues here and skip the rest."),
        ("Are there clues for a boyfriend, girlfriend or husband?", "Yes. The partner set has eight romantic, slightly cheeky rhyming clues leading to places like the kettle, the wardrobe and the car, and the final clue sends them to where you first said “I love you”."),
        ("What prize should be at the end?", "For kids: sweets, a small toy, a book or a homemade card. For a partner: chocolates, a love letter, tickets for a date or a present you’ve been saving."),
        ("Can I turn it into an escape room?", "Yes. Lock the prize in a box and write a code on the last clue, or try our printable Valentine’s escape room for couples, which has coded puzzles instead of riddles."),
    ]
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Valentine’s · Printable · Free</p>
<h1>Valentine’s treasure hunt clues: free printable riddles</h1>
{bl()}
<p class="answer">Here are 18 free printable rhyming clues for a Valentine’s Day treasure hunt: 10 for children, leading around the house to a prize under the kitchen table, and 8 romantic ones for a partner, leading to where you first said “I love you”. Print the cards, hide each clue at the place the one before it describes, and hand over the first clue.</p>
{spec_table([("Clues", "10 for kids, 8 for a partner"), ("Ages", "4+ (kids set), adults (partner set)"), ("Time", "15–30 minutes"), ("Set-up", "10 minutes"), ("You need", "Printer and a prize"), ("Cost", "Free")])}
<div class="btn-row no-print"><button class="btn" data-print>Print all the clues</button><a href="#kids" class="btn ghost">Kids’ clues</a><a href="#partner" class="btn ghost">Clues for a partner</a></div>
<p class="no-print" style="font-size:.92rem;margin:6px 0 0">Free to print. If it made your Valentine’s Day: {BMC}</p>
<p id="print-note" class="callout no-print" hidden>If nothing happened, press <strong>Ctrl + P</strong> (Windows) or <strong>⌘ + P</strong> (Mac).</p>
<div class="no-print">
<h2>How to set up the hunt</h2>
<ol class="steps">
<li>Print the set you want. You don’t have to use every clue: skip any place that doesn’t suit your home.</li>
<li>Put the prize in the last hiding place.</li>
<li>Work backwards: each clue describes where the <em>next</em> clue is hidden. The host note under each card says where it leads.</li>
<li>Hand over Clue 1 and enjoy watching them dash around.</li>
</ol>
<div class="callout">Want something trickier, with codes and a locked box? Try our <a href="../escape-room-for-couples/">Valentine’s escape room for couples</a> or <a href="../escape-room-for-kids/">Valentine’s escape room for kids</a>.</div>
{kit_box("valentine_kids", "Little extras for the hunt")}
<h2>Route at a glance</h2>
<div class="v-cards"><div class="v-card"><h3>Kids’ route</h3><ol>{order_k}</ol></div><div class="v-card"><h3>Partner’s route</h3><ol>{order_p}</ol></div></div>
</div>
<div class="print-only"><h1>Valentine’s treasure hunt clues</h1><p>christmasescaperoom.co.uk · free printable</p></div>
<h2 id="kids" class="no-print">Valentine’s treasure hunt clues for kids</h2>
{cards(KID_CLUES, "Kids’")}
<h2 id="partner" class="no-print">Valentine’s treasure hunt clues for him or her</h2>
{cards(PARTNER_CLUES, "Partner")}
<div class="no-print">
{faq_html(faq)}
<h2>More Valentine’s games</h2>
<ul>{"".join(f'<li><a href="../../{p}">{n}</a>: {d}</li>' for n, p, d in rel_except(path))}</ul>
</div>
</div>"""
    schema = {"@type": "Article", "headline": "Valentine’s treasure hunt clues: free printable riddles", "url": DOMAIN + "/" + path,
              "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"}, "datePublished": ISO, "dateModified": ISO,
              "image": f"{DOMAIN}/assets/og/treasure-hunt-clues.png", "inLanguage": "en-GB"}
    page(path, "Valentine’s Treasure Hunt Clues – Free Printable Riddles",
         "18 free printable Valentine’s treasure hunt clues: 10 rhyming riddles for kids and 8 romantic clues for a partner. Print, hide and hand over clue 1.",
         body, crumbs=[("Valentine’s", "valentines/"), ("Treasure hunt clues", path)],
         schema=[schema, faq_schema(faq)], active="Valentine’s", extra_head=THEME, og_image="assets/og/treasure-hunt-clues.png")


# ---------------------------------------------------------------- online game page
def online():
    import pages_valentine_online as V
    path = V.PATH
    faq = [
        ("Is there a free online Valentine’s escape room?", "Yes. Cupid’s Heart Lock is a free online Valentine’s escape room you play in your browser. Four visitors to a Paris chocolate shop each set a puzzle, and their numbers open Cupid’s heart-shaped box. There’s no download, sign-up or payment."),
        ("Can couples play it together?", "Yes. Play side by side on one screen, or each play tonight’s heart box on your own phone and compare times. Everyone gets the same box on the same day."),
        ("How long does it take?", "Most players finish in 8–15 minutes. On Heartbreaker difficulty you have 20 minutes before the candle burns out, and each hint burns it a minute faster."),
        ("Is it suitable for kids and classrooms?", "Yes. Sweetheart mode suits ages 8 and up, and the puzzles (a letter strip, a symbol code, counting and a memory tune) work well on a classroom whiteboard."),
        ("Is it different every time?", "Yes. The words, the chocolate counter, the tune and the code change every game, so you can play again and again."),
    ]
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Valentine’s · Play online · Free</p>
<h1>Cupid’s Heart Lock: free online Valentine’s escape room</h1>
{bl()}
<p class="answer">Cupid’s Heart Lock is a free animated Valentine’s escape room you play online. It’s the night before Valentine’s Day in a Paris chocolate shop, and Cupid has locked his golden arrows in a heart-shaped box. Four visitors each set a puzzle (a scrambled love letter, a love-lock code, a chocolate counter and a love song) and give you a number for the lock. It takes 8–15 minutes and is different every time.</p>
{spec_table([("Players", "1–4 (share one screen) or race on your own phones"), ("Ages", "8+ (Sweetheart), 12+ (Romantic), teens and adults (Heartbreaker)"), ("Time", "8–15 minutes"), ("Replay", "New puzzles every game, plus a nightly heart box"), ("Works on", "Phone, tablet or computer, with full-screen mode"), ("Cost", "Free, no sign-up")])}
{V.GAME_HTML}
<h2>How to play</h2>
<ol class="steps">
<li><strong>Tap ⛶ Full screen</strong> for the best view.</li>
<li><strong>Choose tonight’s box or a random box</strong>, then pick Sweetheart, Romantic or Heartbreaker.</li>
<li><strong>Meet the four visitors.</strong> Each one sets a puzzle and gives you a number when you solve it.</li>
<li><strong>Open the heart box</strong> by entering the numbers in the order the visitors arrived.</li>
<li><strong>Share your time</strong> with your Valentine or friends and try to beat it tomorrow.</li>
</ol>
<h2>The four visitors</h2>
<table class="compare"><thead><tr><th>Time</th><th>Visitor</th><th>Puzzle</th></tr></thead><tbody>
<tr><td>8 pm</td><td>💘 Cupid</td><td>Unscramble his love letter with a sliding letter strip</td></tr>
<tr><td>9 pm</td><td>🌹 Amélie the Florist</td><td>Read the secret marks on the padlocks of the lovers’ bridge</td></tr>
<tr><td>10 pm</td><td>🍫 Monsieur Gâteau the Chocolatier</td><td>Count the treats on his Valentine’s counter and do the sum</td></tr>
<tr><td>11 pm</td><td>🪗 Henri the Accordion Player</td><td>Watch the hearts light up and play his love song back</td></tr>
</tbody></table>
<h2>A Valentine’s date idea</h2>
<p>Play tonight’s heart box separately on your phones over dinner and see who opens it fastest, then play a Heartbreaker box together. For a game with a real present at the end, try our printable <a href="../escape-room-for-couples/">Valentine’s escape room for couples</a>.</p>
<p>Enjoyed it? {BMC}</p>
{faq_html(faq)}
<h2>More Valentine’s games</h2>
<ul>{"".join(f'<li><a href="../../{p}">{n}</a>: {d}</li>' for n, p, d in rel_except(path))}</ul>
</div>
{V.GAME_JS}"""
    schema = {"@type": ["Game", "CreativeWork"], "name": "Cupid’s Heart Lock", "url": DOMAIN + "/" + path,
              "description": "A free animated online Valentine’s escape room with randomised puzzles, a nightly heart box, three difficulty levels and badges.",
              "genre": ["Escape room", "Puzzle"], "gamePlatform": "Web browser", "isAccessibleForFree": True, "inLanguage": "en-GB",
              "typicalAgeRange": "8-", "timeRequired": "PT15M", "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 4},
              "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"}, "image": f"{DOMAIN}/assets/og/cupids-heart-lock.png",
              "datePublished": ISO, "dateModified": ISO}
    page(path, "Cupid’s Heart Lock: Free Online Valentine’s Escape Room",
         "Play Cupid’s Heart Lock free: an animated online Valentine’s escape room set in a Paris chocolate shop. New puzzles every game, a nightly box and 3 levels.",
         body, crumbs=[("Valentine’s", "valentines/"), ("Cupid’s Heart Lock", path)],
         schema=[schema, faq_schema(faq)], active="Valentine’s", extra_head=THEME + V.CSS, og_image="assets/og/cupids-heart-lock.png")


# ---------------------------------------------------------------- hub
def hub():
    path = "valentines/"
    items = [("💘", "Cupid’s Heart Lock", "valentines/cupids-heart-lock/", "Animated online escape room in a Paris chocolate shop. New puzzles every game.", "Online · Ages 8+ · 8–15 min"),
             ("🔐", "The Key to My Heart", "valentines/escape-room-for-couples/", "Printable escape room for couples. Your partner cracks four clues to find their present.", "Printable · Couples · 20–40 min"),
             ("🏹", "Cupid’s Lost Arrows", "valentines/escape-room-for-kids/", "Printable escape room for kids aged 5–9, at home or in the classroom.", "Printable · Kids & KS1/KS2 · 15–25 min"),
             ("🥂", "The Galentine’s Heist", "valentines/galentines-escape-room/", "Printable party escape room for a night in with friends.", "Printable · 3–8 friends · 30–45 min"),
             ("🗺️", "Valentine’s treasure hunt clues", "valentines/treasure-hunt-clues/", "18 rhyming clues: 10 for kids and 8 for a partner.", "Printable · All ages · 15–30 min")]
    cards = "".join(f'<a class="v-card" href="../{p}"><div class="ic">{ic}</div><h3>{n}</h3><p>{d}</p><div class="tags">{t}</div></a>' for ic, n, p, d, t in items)
    rows = "".join(f'<tr><td><a href="../{p}">{n}</a></td><td>{t.split(" · ")[0]}</td><td>{t.split(" · ")[1]}</td><td>{t.split(" · ")[2]}</td></tr>' for ic, n, p, d, t in items)
    faq = [
        ("What is a Valentine’s escape room?", "A Valentine’s escape room is a puzzle game with a love theme: players solve a chain of clues, codes and riddles to unlock a box or reach a prize. You can play one online or print one and hide the clues around your home."),
        ("Are these Valentine’s escape rooms free?", "Yes. Every game on this page is free to play or print, with no sign-up. Answer keys are included on each printable."),
        ("Which one should I choose?", "For a date night, try The Key to My Heart, which ends with a real present. For children or a classroom, use Cupid’s Lost Arrows. For friends, play The Galentine’s Heist. For something to play right now on any device, open Cupid’s Heart Lock."),
        ("Can I play a Valentine’s escape room online?", "Yes. Cupid’s Heart Lock is a free online Valentine’s escape room with animated scenes, three difficulty levels and a new heart box every night."),
        ("Do I need padlocks or props?", "No. Every game works with just paper. A cheap padlock and a box make the ending more exciting, and each page lists optional props."),
    ]
    body = f"""
<div class="wrap">
<p class="eyebrow">Valentine’s Day · Free</p>
<h1>Free Valentine’s Day escape rooms</h1>
{bl()}
<p class="answer">Here are five free Valentine’s Day escape room games: Cupid’s Heart Lock, an animated escape room you play online; printable escape rooms for couples, for kids and classrooms, and for a Galentine’s night with friends; and 18 printable treasure hunt clues. They all need no sign-up and take 15–45 minutes.</p>
<div class="v-cards">{cards}</div>
<h2>Compare the games</h2>
<table class="compare"><thead><tr><th>Game</th><th>Type</th><th>Best for</th><th>Time</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Valentine’s escape room ideas</h2>
<ul>
<li><strong>Date night at home:</strong> hide The Key to My Heart around the house with a present at the end, then have dinner.</li>
<li><strong>A classroom Valentine’s party:</strong> run Cupid’s Lost Arrows in groups, with the class Valentine’s cards locked in the box.</li>
<li><strong>Galentine’s Day (13 February):</strong> the Galentine’s Heist keeps a group laughing for 45 minutes before the bubbly comes out.</li>
<li><strong>Long-distance couples:</strong> both play tonight’s Cupid’s Heart Lock box and compare times.</li>
</ul>
<p>Every game here is free. If one made your Valentine’s Day: {BMC}</p>
{faq_html(faq)}
<p style="margin-top:24px">Looking for our Christmas games? <a href="../">Visit Christmas Escape Room</a>.</p>
</div>"""
    schema = {"@type": "CollectionPage", "name": "Free Valentine’s Day escape rooms", "url": DOMAIN + "/" + path, "inLanguage": "en-GB",
              "hasPart": [{"@type": "Game", "name": n, "url": DOMAIN + "/" + p} for ic, n, p, d, t in items]}
    page(path, "Free Valentine’s Day Escape Rooms: Online & Printable",
         "Free Valentine’s Day escape rooms: play Cupid’s Heart Lock online, or print games for couples, kids and classrooms, Galentine’s night and a treasure hunt.",
         body, crumbs=[("Valentine’s", path)], schema=[schema, faq_schema(faq)], active="Valentine’s", extra_head=THEME,
         og_image="assets/og/valentines.png")


def build():
    hub(); online(); couples(); kids(); galentines(); treasure_hunt()
