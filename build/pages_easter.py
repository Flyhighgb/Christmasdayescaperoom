"""Easter section: hub, The Golden Egg online game, two printable escape rooms and two egg hunt clue pages."""
import itertools
from layout import page, faq_html, faq_schema, spec_table, byline, kit_box, DOMAIN, PERSON_ID

UPDATED = "20 December 2026"
ISO = "2026-12-20"
BMC = '<a class="bmc" href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a>'
THEME = """<style>
:root{--pine:#3a2d5c;--pine-2:#2a1f45;--berry:#e8743b;--berry-2:#c85a24;--cream:#fbf8ee;--line:#e6e0f0}
.v-cards{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:18px 0}
.v-card{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
.v-card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(58,45,92,.14)}
.v-card .ic{font-size:2rem}.v-card h3{margin:6px 0 4px;color:#5a3a8a}.v-card p{margin:0;font-size:.95rem;color:var(--muted)}
.v-card .tags{margin-top:8px;font-size:.8rem;color:#c85a24;font-weight:700}
.cipher{font:700 1.3rem var(--mono,ui-monospace,monospace);letter-spacing:.14em;background:#fbf8ee;border:1px dashed #c9b6ff;border-radius:10px;padding:10px 12px;word-break:break-word}
.emoji-grid{font-size:1.9rem;line-height:1.5;letter-spacing:.12em;text-align:center}
.keytable{border-collapse:collapse;margin:8px auto}.keytable td,.keytable th{border:1px solid var(--line);padding:4px 10px;text-align:center}
.riddle{font-family:var(--serif);font-size:1.15rem;line-height:1.6;white-space:pre-line}
.morse{font-size:1.6rem;letter-spacing:.1em;text-align:center;line-height:1.6}
</style>"""


def bl(d=UPDATED):
    return byline().replace("22 November 2026", d)


def caesar(text, k):
    return "".join(chr((ord(c) - 65 + k) % 26 + 65) if c.isalpha() else c for c in text.upper())


def a1z26(word):
    return "-".join(str(ord(c) - 64) for c in word.upper())


REL_ALL = [("The Golden Egg", "easter/golden-egg/", "free online Easter escape room"),
           ("Easter escape room for kids", "easter/escape-room-for-kids/", "printable, home or KS1/KS2 classroom"),
           ("Easter escape room for teens & adults", "easter/escape-room-for-teens-adults/", "harder printable for older kids"),
           ("Easter egg hunt clues", "easter/egg-hunt-clues/", "20 rhyming clues, indoor and outdoor"),
           ("Easter egg hunt clues for teens", "easter/egg-hunt-clues-for-teens/", "10 tricky clues and codes")]


def rel_except(path):
    return [r for r in REL_ALL if r[1] != path]


def rel_html(path):
    return "".join(f'<li><a href="../../{p}">{n}</a>: {d}</li>' for n, p, d in rel_except(path))


# ---------------------------------------------------------------- printable template
def eprintable(*, slug, og, name, h1, title, description, answer, spec, story, cards, finale, faq, ages_min, players,
               minutes, kit="easter", extra_sections="", easier="", harder="", audience=""):
    path = f"easter/{slug}/"
    cards_html = "".join(
        f'<article class="clue-card"><div class="num">Card {i+1}</div><h3>{c["title"]}</h3>'
        f'<p><em>{c["intro"]}</em></p>{c["html"]}<p class="hide-where no-print">🐰 Host: {c["hide"]}</p></article>'
        for i, c in enumerate(cards))
    cards_html += (f'<article class="clue-card"><div class="num">Final card</div><h3>{finale["title"]}</h3>{finale["html"]}'
                   f'<p class="hide-where no-print">🐰 Host: {finale["hide"]}</p></article>')
    key_rows = "".join(f"<tr><td>Card {i+1}</td><td><strong>{c['answer']}</strong></td><td>{c['explain']}</td></tr>" for i, c in enumerate(cards))
    breakdown = "".join(f"<li><strong>{c['title']}:</strong> {c.get('type', '')}</li>" for c in cards)
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Easter · Printable · Free{(' · ' + audience) if audience else ''}</p>
<h1>{h1}</h1>
{bl()}
<p class="answer">{answer}</p>
{spec_table(spec)}
<div class="btn-row no-print"><button class="btn" data-print>Print the clue cards</button><a class="btn ghost" href="#answer-key">Answer key</a></div>
<p class="no-print" style="font-size:.92rem;margin:6px 0 0">Free to print. If it made your Easter: {BMC}</p>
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
{kit_box(kit, "Make it extra special")}
{extra_sections}
<h2>The clue cards</h2>
</div>
<div class="print-only"><h1>{name}</h1><p>christmasescaperoom.co.uk · free printable Easter escape room</p></div>
{cards_html}
<section id="answer-key" class="no-print">
<h2>Answer key</h2>
<table class="compare"><thead><tr><th>Card</th><th>Answer</th><th>How it works</th></tr></thead><tbody>{key_rows}</tbody></table>
<h3>Make it easier or harder</h3>
<ul><li><strong>Easier:</strong> {easier}</li><li><strong>Harder:</strong> {harder}</li></ul>
</section>
<div class="no-print">
{faq_html(faq)}
<h2>More Easter games</h2>
<ul>{rel_html(path)}</ul>
</div>
</div>"""
    schema = {"@type": ["Game", "CreativeWork"], "name": name, "url": DOMAIN + "/" + path, "description": description,
              "isAccessibleForFree": True, "inLanguage": "en-GB", "typicalAgeRange": f"{ages_min}-",
              "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": players[0], "maxValue": players[1]},
              "timeRequired": f"PT{minutes}M", "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"},
              "image": f"{DOMAIN}/assets/og/{og}.png", "datePublished": ISO, "dateModified": ISO}
    page(path, title, description, body, crumbs=[("Easter", "easter/"), (name, path)],
         schema=[schema, faq_schema(faq)], active="Easter", extra_head=THEME, og_image=f"assets/og/{og}.png")


# ---------------------------------------------------------------- kids
def kids():
    key = {"🔵": "D", "🟡": "O", "🟣": "R"}
    door = ["🔵", "🟡", "🟡", "🟣"]
    assert "".join(key[c] for c in door) == "DOOR"
    chicks = "🥚🐣🥚🥚🐣🐰🐣🥚🐣🥚🐰🐣"
    assert chicks.count("🐣") == 5
    hop_start, hop = 3, 4
    assert hop_start + hop == 7
    pattern = [2, 4, 6]
    assert pattern[-1] + 2 == 8
    cards = [
        dict(title="The egg colour code", type="Colour code",
             intro="Oh no! The Easter Bunny has lost the key to his basket of chocolate eggs. Follow his clues to find the code!",
             html=f'<p class="emoji-grid">{"".join(door)}</p><table class="keytable"><tr><td>🔵</td><td>🟡</td><td>🟣</td></tr><tr><td>D</td><td>O</td><td>R</td></tr></table><p>Swap each coloured egg for its letter to find where Card 2 is hidden.</p>',
             hide="Hand this card to the children to start.", answer="DOOR", explain="Blue D, yellow O, yellow O, purple R spells DOOR."),
        dict(title="Barnaby’s big hop", type="Number line",
             intro="Barnaby the bunny starts on number 3 and hops 4 places forward.",
             html='<p class="emoji-grid">0 · 1 · 2 · 3🐰 · 4 · 5 · 6 · 7 · 8 · 9 · 10</p><p>Which number does he land on? <strong>Remember it!</strong> It is the first number of the code.</p>'
                  '<p class="riddle">I’m full of stories, page by page,\nwith pirates, princes, beasts that rage.\nPull me off the shelf and look:\nyour next clue is inside a book!</p>',
             hide="Stick this card on the back of the door.", answer="7 · BOOK", explain="3 + 4 = 7. The riddle is a book."),
        dict(title="Count the chicks", type="Counting",
             intro="Some eggs have hatched! How many baby chicks 🐣 can you count?",
             html=f'<p class="emoji-grid">{chicks}</p><p><strong>Remember this number too!</strong> It is the second number of the code.</p>'
                  '<p class="riddle">I’ve got four legs but never hop,\nyou put your lunch and books on top.\nCrawl underneath and have a peek:\nthe last clue’s there, the one you seek!</p>',
             hide="Put this card inside a picture book.", answer="5 · TABLE", explain="There are 5 chicks (🐣). The riddle is a table."),
        dict(title="What comes next?", type="Number pattern",
             intro="Look at the numbers on the eggs. What number comes next?",
             html='<p class="emoji-grid">🥚2 🥚4 🥚6 🥚?</p><p>That is the third number of the code.</p><p><strong>Now open the Easter Bunny’s basket!</strong> Use your three numbers in order.</p>',
             hide="Tape this card under a table.", answer="8 · code 758", explain="The numbers go up in twos: 2, 4, 6, 8. The code is 7-5-8."),
    ]
    finale = dict(title="You found the Easter eggs!",
                  html='<p class="riddle">Hip hop hooray, you cracked the code!\nThe Easter Bunny is overjoyed.\nShare the eggs with all your friends.\nHappy Easter! The hunt now ends.</p>',
                  hide="Put this card in the locked box with the chocolate eggs.",
                  setup="Put the chocolate eggs in a box or basket with a 3-digit lock set to <strong>758</strong>, or in a bag marked “Code: _ _ _”.")
    faq = [
        ("Is there a free Easter escape room for kids?", "Yes. The Easter Bunny’s Lost Key is a free printable Easter escape room for children aged 5 to 9. They crack an egg colour code, hop along a number line, count chicks and finish a number pattern to open the basket with the code 758. It takes 15–25 minutes."),
        ("Does it work in a KS1 or KS2 classroom?", "Yes. It was written for KS1 and lower KS2: the hiding places are a door, a book and a table, which every classroom has. For a whole class, print one set per group of 4–6 on different coloured paper so groups don’t mix up their cards."),
        ("What maths does it practise?", "Counting, adding on a number line and spotting a pattern of counting in twos, plus reading riddles. It makes a fun end-of-term Easter activity in Year 1 to Year 3."),
        ("What age is it for?", "Ages 5 to 9. Younger children will need a grown-up to read the riddles; seven- to nine-year-olds can usually play on their own."),
        ("Can I use it with an Easter egg hunt?", "Yes. Hide a few mini eggs next to each card, or finish the escape room with our free printable Easter egg hunt clues for an extra-long Easter morning."),
    ]
    eprintable(slug="escape-room-for-kids", og="easter-escape-room-kids", name="The Easter Bunny’s Lost Key",
               h1="The Easter Bunny’s Lost Key: free Easter escape room for kids",
               title="Easter Escape Room for Kids – Free Printable (Ages 5–9)",
               description="Free printable Easter escape room for kids aged 5–9, for home or the KS1/KS2 classroom. Colour code, number line, counting and patterns. Answer key included.",
               answer="The Easter Bunny’s Lost Key is a free printable Easter escape room for children aged 5 to 9, at home or in a KS1 or KS2 classroom. Children crack an egg colour code, hop along a number line, count baby chicks and finish a number pattern to open the Easter Bunny’s basket with the code 758. It takes 15–25 minutes and needs only a printer.",
               spec=[("Players", "1–6 per set (print one set per group)"), ("Ages", "5–9 (KS1 and lower KS2)"), ("Time", "15–25 minutes"),
                     ("Set-up", "5 minutes"), ("You need", "Printer, a box or basket, chocolate eggs, optional 3-digit lock"), ("Puzzles", "4 + a locked basket")],
               story="The Easter Bunny was in such a hurry this morning that he locked his basket of chocolate eggs and dropped the key! Follow his trail of clues around the house or classroom to find the three numbers that open it.",
               cards=cards, finale=finale, faq=faq, ages_min=5, players=(1, 6), minutes=25, kit="easter_kids", audience="Kids & classroom",
               easier="Read the riddles aloud and give clues by pointing. For the youngest, skip the riddles and hand each card over in turn.",
               harder="For ages 8–9, change the number line to “starts on 3 and hops 4 twice” (code 11-5-8 with a 4-digit lock), or set a 15-minute timer.",
               extra_sections="<h2>Using it in the classroom</h2><ul><li>Split the class into groups of 4–6 and give each group a different colour set of cards.</li><li>Hide each set on a different door, book and table so groups don’t follow each other.</li><li>Finish with a class egg hunt or a mini egg for every child.</li></ul>")


# ---------------------------------------------------------------- teens & adults
MORSE = {"S": "...", "O": "---", "F": "..-.", "A": ".-"}


def teens():
    word = "SOFA"
    morse = " / ".join("".join("🥚" if s == "." else "🥕" for s in MORSE[c]) for c in word)
    grid = [["B", "K", "E", "T", "A", "S"], ["O", "H", "C", "L", "P", "M"]]
    target = "BOOKCASE"
    coords = []
    used = {}
    for ch in target:
        for r in range(2):
            for c in range(6):
                if grid[r][c] == ch:
                    coords.append(f"{'AB'[r]}{c+1}")
                    break
            else:
                continue
            break
    assert len(coords) == len(target)
    assert "".join(grid["AB".index(x[0])][int(x[1:]) - 1] for x in coords) == target
    grid_html = '<table class="keytable"><tr><th></th>' + "".join(f"<th>{i}</th>" for i in range(1, 7)) + "</tr>" + "".join(
        f"<tr><th>{'AB'[r]}</th>" + "".join(f"<td>🥚<br>{grid[r][c]}</td>" for c in range(6)) + "</tr>" for r in range(2)) + "</table>"
    # egg-uations: 3 eggs = 21 -> egg 7; egg + bunny = 12 -> bunny 5; bunny x carrot = 25 -> carrot 5; egg + bunny x carrot = 7 + 25 = 32
    egg, bunny = 21 // 3, 12 - 21 // 3
    carrot = 25 // bunny
    assert (egg, bunny, carrot) == (7, 5, 5) and egg + bunny * carrot == 32
    assert sorted("ZERFEER") == sorted("FREEZER")
    sols = []
    for perm in itertools.permutations(["Barnaby", "Clover", "Dot", "Fern"]):
        pos = {n: i + 1 for i, n in enumerate(perm)}
        if not pos["Clover"] < pos["Fern"]: continue
        if pos["Dot"] in (1, 4): continue
        if pos["Barnaby"] != pos["Dot"] + 1: continue
        if pos["Fern"] == 4: continue
        sols.append(pos)
    assert len(sols) == 1
    s = sols[0]
    tail = f"{s['Barnaby']}{s['Clover']}"
    code = "32" + tail
    cards = [
        dict(title="Eggs and carrots", type="Morse code",
             intro="The Easter Bunny taps messages with his feet. A small egg is a short tap and a carrot is a long one.",
             html=f'<p class="morse">{morse}</p><table class="keytable"><tr>' + "".join(f"<td>{k}</td>" for k in "ADEFKORS") + "</tr><tr>" +
                  "".join(f"<td>{''.join('🥚' if s == '.' else '🥕' for s in m)}</td>" for m in [".-", "-..", ".", "..-.", "-.-", "---", ".-.", "..."]) + "</tr></table><p>Decode the four letters to find where Card 2 is hidden.</p>",
             hide="Hand this card to the players to start.", answer="SOFA", explain="🥚🥚🥚 S · 🥕🥕🥕 O · 🥚🥚🥕🥚 F · 🥚🥕 A spells SOFA."),
        dict(title="The egg box", type="Grid coordinates",
             intro="Each egg in this box has a letter painted on it. Rows are A and B; columns are 1 to 6.",
             html=f'{grid_html}<p class="cipher">{" ".join(coords)}</p><p>Read the eggs in this order to find where Card 3 is hidden.</p>',
             hide="Tuck this card down the back of the sofa cushions.", answer=target,
             explain=f"{' '.join(coords)} reads B-O-O-K-C-A-S-E."),
        dict(title="Egg-uations", type="Picture algebra and an anagram",
             intro="Each picture stands for a number. Remember: multiply before you add!",
             html='<p class="emoji-grid">🥚 + 🥚 + 🥚 = 21</p><p class="emoji-grid">🥚 + 🐰 = 12</p><p class="emoji-grid">🐰 × 🥕 = 25</p><p class="emoji-grid">🥚 + 🐰 × 🥕 = ?</p>'
                  '<p>Your answer is the <strong>first two digits</strong> of the final code.</p><p>The last card is chilling somewhere cold: <span class="cipher" style="display:inline-block;padding:2px 10px">ZERFEER</span></p>',
             hide="Slide this card between two books on the bookcase.", answer="32 · FREEZER",
             explain="Egg = 7, bunny = 5, carrot = 5. 7 + 5 × 5 = 7 + 25 = 32 (not 60). ZERFEER is an anagram of FREEZER."),
        dict(title="The great hop race", type="Logic puzzle",
             intro="Four bunnies raced across the meadow and finished in places 1 to 4. Work out who finished where.",
             html="<ul><li>Clover finished ahead of Fern.</li><li>Dot was neither first nor last.</li><li>Barnaby crossed the line straight after Dot.</li><li>Fern didn’t finish last.</li></ul>"
                  "<p><strong>The last two digits of the code</strong> are Barnaby’s place, then Clover’s place.</p>",
             hide="Tape this card to the outside of the freezer door.", answer=f"{tail} · code {code}",
             explain=f"Fern isn’t last, and Clover beats Fern, so Clover isn’t last. Dot isn’t last either, so Barnaby must be 4th, which puts Dot 3rd. Clover beats Fern, so Clover is 1st and Fern 2nd. Barnaby {s['Barnaby']}, Clover {s['Clover']}: code {code}."),
    ]
    finale = dict(title="Heist complete!",
                  html='<p class="riddle">You cracked the code and beat the clock.\nThe golden eggs are out of lock.\nHappy Easter, egg-sperts!</p>',
                  hide="Put this card in the locked box with the eggs.",
                  setup=f"Lock the Easter eggs (or a voucher, or a bigger prize) in a box with a 4-digit padlock set to <strong>{code}</strong>, or seal them in a bag marked “Code: _ _ _ _”.")
    faq = [
        ("Is there a free Easter escape room for teens and adults?", f"Yes. The Great Easter Egg Heist is a free printable Easter escape room for older kids, teens and adults. Players crack egg-and-carrot Morse code, read an egg-box grid, solve picture algebra with a BIDMAS trap and finish a logic puzzle to open the box with the code {code}. It takes 30–45 minutes."),
        ("How hard is it?", "It’s designed for ages 11 and up. Most families with teenagers finish in 30–45 minutes; puzzle fans can try to beat 20 minutes. The answer key explains every step if you get stuck."),
        ("Can a whole family play together?", "Yes. Mixed ages work well: younger children can do the egg-box grid and the anagram, while teenagers and adults tackle the Morse code, the algebra and the logic puzzle."),
        ("Why is 7 + 5 × 5 not 60?", "Because multiplication comes before addition (BIDMAS), so it’s 7 + 25 = 32. It’s a deliberate trap, and the most common mistake in the game."),
        ("Do I need a padlock?", f"No. A 4-digit padlock makes the ending feel real, but you can put the prize in a bag marked “Code: _ _ _ _” and only hand it over for {code}."),
    ]
    eprintable(slug="escape-room-for-teens-adults", og="easter-escape-room-teens", name="The Great Easter Egg Heist",
               h1="The Great Easter Egg Heist: free Easter escape room for teens and adults",
               title="Easter Escape Room for Teens & Adults – Free Printable",
               description="Free printable Easter escape room for teens and adults: Morse code, an egg-box grid, picture algebra and a logic puzzle. 30–45 minutes, answers included.",
               answer=f"The Great Easter Egg Heist is a free printable Easter escape room for older kids, teens and adults. Players decode egg-and-carrot Morse code, read an egg-box grid, solve picture algebra with a BIDMAS trap and crack a logic puzzle to open the box with the code {code}. It takes 30–45 minutes, works for 2–6 players and needs only a printer.",
               spec=[("Players", "2–6"), ("Ages", "11+ (teens, adults and mixed-age families)"), ("Time", "30–45 minutes"),
                     ("Set-up", "10 minutes"), ("You need", "Printer, a box of eggs or a prize, optional 4-digit padlock"), ("Puzzles", "4 + a locked box")],
               story="Someone has locked the family’s Easter eggs in a box and left a trail of tricky clues around the house. Crack the Easter Bunny’s Morse code, read the painted egg box and outsmart the egg-uations to win the eggs back.",
               cards=cards, finale=finale, faq=faq, ages_min=11, players=(2, 6), minutes=45, audience="Teens & adults",
               easier="Give them the Morse key for every letter (A to Z), and tell them to multiply first on Card 3.",
               harder="Remove the Morse key from Card 1 and the anagram hint “somewhere cold”, and set a 25-minute timer.")


# ---------------------------------------------------------------- egg hunt clues
INDOOR = [
    ("Fridge", "Behind my door it’s chilly in here,\nI keep the milk and juice all year.\nOpen me up, don’t let out the cold:\nan Easter clue is in my hold!"),
    ("Bath", "Splish and splash and bubbles galore,\nfill me with water, then pour some more.\nLook in me now (I’m empty and dry):\nthere’s a clue in here, oh my, oh my!"),
    ("Washing machine", "Round and round your clothes all go,\nI swish them fast and swish them slow.\nPeek through my window, round and clear:\nthe Easter Bunny left something here!"),
    ("Bookshelf", "I hold the books you love to read,\nwith tales of every kind you need.\nSearch along each shelf and row:\na clue is tucked in there, you know!"),
    ("Under your pillow", "When it’s bedtime and lights go out,\nI’m soft and squishy, there’s no doubt.\nLift me up from off your bed:\na clue is where you lay your head!"),
    ("Shoes by the door", "We take you running, jumping, out to play,\nyou put us on at the start of the day.\nLook inside us, near your toes:\nwhat’s in there? Nobody knows!"),
    ("Sofa cushions", "We’re comfy, squashy, soft and wide,\nthe whole family sits side by side.\nDig down deep beneath the seat:\nthere’s a clue and a chocolate treat!"),
    ("Toy box", "I’m full of dolls and cars and bricks,\nand games and puzzles, tricks and kicks.\nRummage round inside of me:\nan Easter clue is there, you’ll see!"),
    ("Kitchen drawer with tea towels", "I’m in the kitchen, I slide in and out,\nI keep the tea towels, there’s no doubt.\nPull me open, give a peep:\na clue is hiding in the heap!"),
    ("Plant pot", "I sit by the window soaking up sun,\nwith leaves and soil, I’m a green one.\nLook beside my pot so round:\nanother clue is waiting to be found!"),
    ("Doormat", "Wipe your feet when you come in,\nI catch the mud and dirt and grim.\nLift a corner, take a look:\nthere’s a clue beneath this nook!"),
    ("Prize: the dining table", "You’ve hopped all over, near and far,\nwhat a clever bunny you are!\nGo where we sit to share our tea:\nunder the table, a treat from me!"),
]
OUTDOOR = [
    ("Watering can", "I’ve got a spout and a handle too,\nI help the flowers grow for you.\nTip me up and have a look:\na clue is hiding in my nook!"),
    ("Flower pot", "Daffodils and tulips grow in me,\nin pinks and yellows, pretty as can be.\nLook behind my clay pot wall:\nthere’s a clue, the best of all!"),
    ("Slide or swing", "Up I go and down I zoom,\nwhooosh! I give you lots of room.\nCheck underneath where your feet touch ground:\nanother clue is waiting to be found!"),
    ("Shed door", "I keep the spades and rakes inside,\nand bikes and balls and things you hide.\nLook on my door, but don’t go in:\na clue is stuck there with a pin!"),
    ("Wheelbarrow", "One wheel in front and handles two,\nI carry soil and leaves for you.\nPeek inside, there’s something there:\nan Easter clue, if you dare!"),
    ("Bird table", "The robins and the blue tits come\nto eat their seeds and crumbs, yum yum!\nLook underneath where the birdies feed:\nthere’s a clue, yes indeed!"),
    ("Wellies", "When it rains and puddles grow,\nyou pull us on from heel to toe.\nShake us out and look inside:\nthat’s where the next clue likes to hide!"),
    ("Prize: the biggest tree", "You’ve searched the garden high and low,\nnow to the tallest tree you go.\nLook at its roots, down near the ground:\nthe Easter treasure can be found!"),
]


def hunt_page(path, h1, title, desc, answer, spec, sets, faq, intro_extra, og, kit):
    def cards(clues, label):
        return "".join(f'<article class="clue-card"><div class="num">{label} clue {i+1}</div><p class="riddle">{t}</p>'
                       f'<p class="hide-where no-print">🐰 Leads to: <strong>{loc}</strong>. Hide this clue at the place before it.</p></article>'
                       for i, (loc, t) in enumerate(clues))
    routes = "".join(f'<div class="v-card"><h3>{lab}</h3><ol>{"".join(f"<li>{l}</li>" for l, _ in cl)}</ol></div>' for lab, _id, cl in sets)
    jumps = "".join(f'<a href="#{_id}" class="btn ghost">{lab}</a>' for lab, _id, cl in sets)
    secs = "".join(f'<h2 id="{_id}" class="no-print">{lab}</h2>{cards(cl, lab.split(" ")[0])}' for lab, _id, cl in sets)
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Easter · Printable · Free</p>
<h1>{h1}</h1>
{bl()}
<p class="answer">{answer}</p>
{spec_table(spec)}
<div class="btn-row no-print"><button class="btn" data-print>Print all the clues</button>{jumps}</div>
<p class="no-print" style="font-size:.92rem;margin:6px 0 0">Free to print. If it made your Easter: {BMC}</p>
<p id="print-note" class="callout no-print" hidden>If nothing happened, press <strong>Ctrl + P</strong> (Windows) or <strong>⌘ + P</strong> (Mac).</p>
<div class="no-print">
<h2>How to set up the hunt</h2>
<ol class="steps">
<li>Print the clues you want. Skip any that don’t suit your home or garden.</li>
<li>Put the prize in the last hiding place.</li>
<li>Work backwards: each clue points to where the <em>next</em> clue is hidden. The note under each card says where it leads.</li>
<li>Pop a mini egg next to each clue, then hand over Clue 1.</li>
</ol>
{intro_extra}
{kit_box(kit, "Easter egg hunt extras")}
<h2>Routes at a glance</h2>
<div class="v-cards">{routes}</div>
</div>
<div class="print-only"><h1>{h1}</h1><p>christmasescaperoom.co.uk · free printable</p></div>
{secs}
<div class="no-print">
{faq_html(faq)}
<h2>More Easter games</h2>
<ul>{rel_html(path)}</ul>
</div>
</div>"""
    schema = {"@type": "Article", "headline": h1, "url": DOMAIN + "/" + path, "author": {"@id": PERSON_ID},
              "publisher": {"@id": DOMAIN + "/#org"}, "datePublished": ISO, "dateModified": ISO,
              "image": f"{DOMAIN}/assets/og/{og}.png", "inLanguage": "en-GB"}
    page(path, title, desc, body, crumbs=[("Easter", "easter/"), (h1.split(":")[0], path)],
         schema=[schema, faq_schema(faq)], active="Easter", extra_head=THEME, og_image=f"assets/og/{og}.png")


def egg_hunt():
    faq = [
        ("How do you set up an Easter egg hunt with clues?", "Print the clue cards, put the prize in the last hiding place, then work backwards: hide each clue where the one before it points. Hand over the first clue to start. Pop a mini egg beside each clue so every stop has a reward."),
        ("How many Easter egg hunt clues do you need?", "Eight to twelve clues is ideal for children aged 4 to 10: about 20–30 minutes of hunting. Use fewer for toddlers and add the outdoor clues for a longer hunt."),
        ("Do you have outdoor Easter egg hunt clues?", "Yes. There are 8 garden clues, leading to the watering can, flower pots, the slide or swing, the shed, the wheelbarrow, the bird table, the wellies and finally the biggest tree."),
        ("What age are these clues for?", "Ages 4 to 10. Younger children may need the rhymes read to them. For older kids and teenagers, try our tricky Easter egg hunt clues for teens, with codes and cryptic riddles."),
        ("Can I mix indoor and outdoor clues?", "Yes. Use the indoor clues first and finish in the garden, or swap the last indoor clue for the first outdoor one so the hunt heads outside."),
    ]
    hunt_page("easter/egg-hunt-clues/", "Easter egg hunt clues: 20 free printable rhyming riddles",
              "Easter Egg Hunt Clues – 20 Free Printable Rhyming Riddles",
              "20 free printable Easter egg hunt clues for kids: 12 indoor and 8 outdoor rhyming riddles that lead to a prize. Print, hide and hand over clue 1.",
              "Here are 20 free printable rhyming Easter egg hunt clues for children aged 4 to 10: 12 indoor clues leading around the house to a prize under the dining table, and 8 outdoor clues leading round the garden to the biggest tree. Print the cards, hide each clue where the one before it points, and hand over Clue 1.",
              [("Clues", "12 indoor, 8 outdoor"), ("Ages", "4–10"), ("Time", "20–40 minutes"), ("Set-up", "10 minutes"), ("You need", "Printer, mini eggs and a prize"), ("Cost", "Free")],
              [("Indoor clues", "indoor", INDOOR), ("Outdoor clues", "outdoor", OUTDOOR)], faq,
              '<div class="callout">Want something with codes and a locked basket? Try our <a href="../escape-room-for-kids/">Easter escape room for kids</a>, or <a href="../egg-hunt-clues-for-teens/">tricky clues for teens</a>.</div>',
              "easter-egg-hunt-clues", "easter_kids")


def teen_hunt():
    clues = [
        ("Fridge", f"Decode the numbers (A = 1, B = 2…):\n{a1z26('FRIDGE')}"),
        ("Bathtub", "Unscramble me:\nBUT BATH"),
        ("Computer keyboard", "I have keys but open no locks.\nI have space but no room.\nYou can enter, but you can’t go inside."),
        ("Washing machine", "Read me backwards:\nENIHCAM GNIHSAW"),
        ("Mirror", f"Every letter has moved one place along the alphabet:\n{caesar('MIRROR', 1)}"),
        ("Towel", "The more I dry, the wetter I get.\nFind me hanging in the bathroom."),
        ("Clock", "I have a face but never smile,\nand hands that never clap.\nI run all day but never move."),
        ("Plant pot", "Take the first letter of each:\nPear · Lemon · Apple · Nectarine · Tomato\n…then find the pot."),
        ("Wardrobe", "I have a neck but no head,\ntwo arms but no hands.\nYou’ll find lots of me hanging together. Look where I hang."),
        ("Prize: behind the sofa", f"Last one. Decode the numbers, then look behind it:\n{a1z26('SOFA')}"),
    ]
    assert caesar("MIRROR", 1) == "NJSSPS" and sorted("BUTBATH") == sorted("BATHTUB") and "".join(w[0] for w in ["Pear", "Lemon", "Apple", "Nectarine", "Tomato"]) == "PLANT"
    faq = [
        ("What are good Easter egg hunt clues for teenagers?", "Teenagers like clues they have to crack: number codes (A = 1, B = 2), anagrams, words written backwards, cryptic ‘what am I?’ riddles and acrostics. This set mixes all of them, with 10 clues that lead to a prize behind the sofa."),
        ("Are these clues hard enough for adults?", "They’re pitched at ages 11 and up, so adults will find them quick but fun. For a proper challenge, try The Great Easter Egg Heist, our printable Easter escape room for teens and adults."),
        ("How long does the teen Easter hunt take?", "Around 15–25 minutes for a teenager on their own, or faster in a team. Add a timer and a leaderboard for siblings to race each other."),
        ("What prize should I use for teenagers?", "A big chocolate egg is a classic, but vouchers, cinema tickets, gaming credit or a ‘get out of chores’ card go down well too."),
        ("Can I change the hiding places?", "Yes. Swap any clue for a place in your home and write your own code with the A = 1, B = 2 trick."),
    ]
    hunt_page("easter/egg-hunt-clues-for-teens/", "Easter egg hunt clues for teens: 10 tricky printable riddles",
              "Easter Egg Hunt Clues for Teens – 10 Tricky Free Riddles",
              "10 free printable Easter egg hunt clues for teenagers and older kids: number codes, anagrams, backwards words and cryptic riddles leading to a prize.",
              "Here are 10 free printable Easter egg hunt clues for teenagers and older kids. Each one is a puzzle to crack, from number codes (A = 1, B = 2) and anagrams to words written backwards and cryptic ‘what am I?’ riddles, and they lead around the house to a prize behind the sofa. Print, hide each clue where the one before it points, and hand over Clue 1.",
              [("Clues", "10 tricky clues with answers"), ("Ages", "11+ (teens and adults)"), ("Time", "15–25 minutes"), ("Set-up", "10 minutes"), ("You need", "Printer and a prize"), ("Cost", "Free")],
              [("Tricky clues for teens", "teens", clues)], faq,
              '<div class="callout">Want codes and a locked box? Try <a href="../escape-room-for-teens-adults/">The Great Easter Egg Heist</a>, our Easter escape room for teens and adults.</div>',
              "easter-egg-hunt-clues-teens", "easter")


# ---------------------------------------------------------------- online
def online():
    import pages_easter_online as E
    path = E.PATH
    faq = [
        ("Is there a free online Easter escape room?", "Yes. The Golden Egg is a free animated Easter escape room you play in your browser. Four animal friends visit the Easter Bunny’s burrow, each sets a puzzle, and their numbers crack open the Golden Egg. There’s no download, sign-up or payment."),
        ("What age is it for?", "Little Chick mode suits ages 6 and up, Busy Bunny suits ages 10 and up, and Golden Hare is for teenagers and adults, with a 20-minute candle that burns down."),
        ("Can a family play together?", "Yes. Put it on the TV in full-screen mode and let everyone shout out answers, or each play today’s Golden Egg on your own phone and compare times. Everyone gets the same egg on the same day."),
        ("Does it work in the classroom?", "Yes. Run Little Chick or Busy Bunny on the whiteboard: the puzzles practise reading, counting, multiplication and memory, and it makes a great end-of-term Easter activity."),
        ("Is it different every time?", "Yes. The words, the basket, the bell tune and the code change every game, so you can play again and again over the Easter holidays."),
    ]
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Easter · Play online · Free</p>
<h1>The Golden Egg: free online Easter escape room</h1>
{bl()}
<p class="answer">The Golden Egg is a free animated Easter escape room you play online. It’s Easter morning in the Easter Bunny’s burrow, and every chocolate egg in the world is locked inside the Golden Egg. Four animal friends hop by before sunrise, each with a puzzle (painted egg letters, a henhouse code, an Easter basket to count and a bell tune) and a number for the lock. It takes 8–15 minutes and is different every time.</p>
{spec_table([("Players", "1–6 (share one screen) or race on your own phones"), ("Ages", "6+ (Little Chick), 10+ (Busy Bunny), teens and adults (Golden Hare)"), ("Time", "8–15 minutes"), ("Replay", "New puzzles every game, plus a daily Golden Egg"), ("Works on", "Phone, tablet, computer or TV, with full-screen mode"), ("Cost", "Free, no sign-up")])}
{E.GAME_HTML}
<h2>How to play</h2>
<ol class="steps">
<li><strong>Tap ⛶ Full screen</strong> for the best view.</li>
<li><strong>Choose today’s egg or a random egg</strong>, then pick Little Chick, Busy Bunny or Golden Hare.</li>
<li><strong>Meet the four visitors.</strong> Each sets a puzzle and gives you a number when you solve it.</li>
<li><strong>Crack the Golden Egg</strong> by entering the numbers in the order the visitors arrived.</li>
<li><strong>Share your time</strong> with family and friends and try to beat it tomorrow.</li>
</ol>
<h2>The four visitors</h2>
<table class="compare"><thead><tr><th>Time</th><th>Visitor</th><th>Puzzle</th></tr></thead><tbody>
<tr><td>5 am</td><td>🐰 Barnaby the Easter Bunny</td><td>Read his painted eggs with a sliding letter strip</td></tr>
<tr><td>6 am</td><td>🐔 Henrietta the Hen</td><td>Decode the secret marks on the henhouse eggs</td></tr>
<tr><td>7 am</td><td>🐣 Pip the Chick</td><td>Count everything in the Easter basket and do the sum</td></tr>
<tr><td>8 am</td><td>🐑 Lottie the Lamb</td><td>Watch the eggs light up and ring her spring bells back</td></tr>
</tbody></table>
<h2>Easter holiday ideas</h2>
<ul>
<li><strong>Easter morning:</strong> play The Golden Egg before the egg hunt, then follow our <a href="../egg-hunt-clues/">printable Easter egg hunt clues</a>.</li>
<li><strong>A rainy day:</strong> play a new random egg on each difficulty and collect all seven badges.</li>
<li><strong>The classroom:</strong> put it on the whiteboard on the last day of term.</li>
</ul>
<p>Enjoyed it? {BMC}</p>
{faq_html(faq)}
<h2>More Easter games</h2>
<ul>{rel_html(path)}</ul>
</div>
{E.GAME_JS}"""
    schema = {"@type": ["Game", "CreativeWork"], "name": "The Golden Egg", "url": DOMAIN + "/" + path,
              "description": "A free animated online Easter escape room with randomised puzzles, a daily Golden Egg, three difficulty levels and badges.",
              "genre": ["Escape room", "Puzzle"], "gamePlatform": "Web browser", "isAccessibleForFree": True, "inLanguage": "en-GB",
              "typicalAgeRange": "6-", "timeRequired": "PT15M", "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 6},
              "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"}, "image": f"{DOMAIN}/assets/og/easter-golden-egg.png",
              "datePublished": ISO, "dateModified": ISO}
    page(path, "The Golden Egg: Free Online Easter Escape Room Game",
         "Play The Golden Egg free: an animated online Easter escape room in the Easter Bunny’s burrow. New puzzles every game, a daily egg and 3 levels for ages 6+.",
         body, crumbs=[("Easter", "easter/"), ("The Golden Egg", path)],
         schema=[schema, faq_schema(faq)], active="Easter", extra_head=THEME + E.CSS, og_image="assets/og/easter-golden-egg.png")


# ---------------------------------------------------------------- hub
def hub():
    path = "easter/"
    items = [("🥚", "The Golden Egg", "easter/golden-egg/", "Animated online escape room in the Easter Bunny’s burrow. New puzzles every game.", "Online · Ages 6+ · 8–15 min"),
             ("🐰", "The Easter Bunny’s Lost Key", "easter/escape-room-for-kids/", "Printable escape room for kids aged 5–9, at home or in the classroom.", "Printable · Kids & KS1/KS2 · 15–25 min"),
             ("🕵️", "The Great Easter Egg Heist", "easter/escape-room-for-teens-adults/", "Harder printable escape room with Morse code, algebra and logic.", "Printable · Teens & adults · 30–45 min"),
             ("🧺", "Easter egg hunt clues", "easter/egg-hunt-clues/", "20 rhyming clues: 12 indoor and 8 for the garden.", "Printable · Ages 4–10 · 20–40 min"),
             ("🧩", "Easter egg hunt clues for teens", "easter/egg-hunt-clues-for-teens/", "10 tricky clues: codes, anagrams and cryptic riddles.", "Printable · Teens · 15–25 min")]
    cards = "".join(f'<a class="v-card" href="../{p}"><div class="ic">{ic}</div><h3>{n}</h3><p>{d}</p><div class="tags">{t}</div></a>' for ic, n, p, d, t in items)
    rows = "".join(f'<tr><td><a href="../{p}">{n}</a></td><td>{t.split(" · ")[0]}</td><td>{t.split(" · ")[1]}</td><td>{t.split(" · ")[2]}</td></tr>' for ic, n, p, d, t in items)
    faq = [
        ("What is an Easter escape room?", "An Easter escape room is a puzzle game with an Easter theme: players solve a chain of codes, riddles and clues to unlock a basket or box of eggs. You can play one online or print one and hide the clues around your home, classroom or garden."),
        ("Are these Easter escape rooms free?", "Yes. Every game here is free to play or print, with no sign-up. Each printable has a full answer key."),
        ("When is Easter 2027?", "Easter Sunday 2027 is on 28 March. Good Friday is 26 March and Easter Monday is 29 March, both UK bank holidays."),
        ("Which one should I choose?", "For young children or a KS1/KS2 class, use The Easter Bunny’s Lost Key. For teenagers and adults, try The Great Easter Egg Heist. For something to play right now on any device, open The Golden Egg. For Easter morning, print the egg hunt clues."),
        ("Can I play an Easter escape room online?", "Yes. The Golden Egg is a free animated online Easter escape room with three difficulty levels and a new egg every day."),
    ]
    body = f"""
<div class="wrap">
<p class="eyebrow">Easter · Free</p>
<h1>Free Easter escape rooms and egg hunt clues</h1>
{bl()}
<p class="answer">Here are five free Easter games: The Golden Egg, an animated escape room you play online; printable Easter escape rooms for kids and KS1/KS2 classrooms, and for teens and adults; and 30 printable Easter egg hunt clues, from rhyming riddles for little ones to tricky codes for teenagers. They all need no sign-up and take 15–45 minutes.</p>
<div class="v-cards">{cards}</div>
<h2>Compare the games</h2>
<table class="compare"><thead><tr><th>Game</th><th>Type</th><th>Best for</th><th>Time</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Easter escape room ideas</h2>
<ul>
<li><strong>Easter morning:</strong> play The Golden Egg in your pyjamas, then hand over the first egg hunt clue.</li>
<li><strong>The last day of term:</strong> run The Easter Bunny’s Lost Key in groups, with mini eggs locked in the basket.</li>
<li><strong>Older kids who are “too old” for egg hunts:</strong> The Great Easter Egg Heist or the tricky clues for teens.</li>
<li><strong>Family get-togethers over the bank holiday weekend</strong> (Good Friday 26 March to Easter Monday 29 March 2027): mixed teams of kids and grown-ups.</li>
</ul>
<p>Every game here is free. If one made your Easter: {BMC}</p>
{faq_html(faq)}
<p style="margin-top:24px">Looking for other seasons? <a href="../valentines/">Valentine’s escape rooms</a> · <a href="../">Christmas escape rooms</a></p>
</div>"""
    schema = {"@type": "CollectionPage", "name": "Free Easter escape rooms and egg hunt clues", "url": DOMAIN + "/" + path, "inLanguage": "en-GB",
              "hasPart": [{"@type": "Game", "name": n, "url": DOMAIN + "/" + p} for ic, n, p, d, t in items]}
    page(path, "Free Easter Escape Rooms: Online & Printable Games",
         "Free Easter escape rooms: play The Golden Egg online, or print games for kids, KS1/KS2 classrooms, teens and adults, plus 30 Easter egg hunt clues.",
         body, crumbs=[("Easter", path)], schema=[schema, faq_schema(faq)], active="Easter", extra_head=THEME,
         og_image="assets/og/easter.png")


def build():
    hub(); online(); kids(); teens(); egg_hunt(); teen_hunt()
