import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pages_main, pages_games, pages_tools, pages_occasions, pages_builder, pages_teamrace, pages_legal, pages_teambuilding, pages_workshop, pages_scrooge_online, pages_valentines, pages_easter
from layout import DOMAIN, OUT

pages_main.build(); pages_games.build(); pages_tools.build(); pages_occasions.build(); pages_builder.build(); pages_teamrace.build(); pages_legal.build(); pages_teambuilding.build(); pages_workshop.build(); pages_scrooge_online.build(); pages_valentines.build(); pages_easter.build()

urls = []
for root, dirs, files in os.walk(OUT):
    if "index.html" in files and "/assets" not in root and 'content="noindex' not in open(os.path.join(root, "index.html")).read():
        p = os.path.relpath(root, OUT)
        urls.append("" if p == "." else p + "/")
LASTMOD = {"easter/": "2026-12-20", "easter/golden-egg/": "2026-12-20", "easter/escape-room-for-kids/": "2026-12-20", "easter/escape-room-for-teens-adults/": "2026-12-20", "easter/egg-hunt-clues/": "2026-12-20", "easter/egg-hunt-clues-for-teens/": "2026-12-20", "valentines/": "2026-12-18", "valentines/cupids-heart-lock/": "2026-12-18", "valentines/escape-room-for-couples/": "2026-12-18", "valentines/escape-room-for-kids/": "2026-12-18", "valentines/galentines-escape-room/": "2026-12-18", "valentines/treasure-hunt-clues/": "2026-12-18", "play-online/scrooges-safe-online/": "2026-12-16", "printable/scrooges-safe/": "2026-12-16", "printable/advent-calendar/": "2026-12-16", "play-online/escape-santas-workshop/": "2026-12-11", "": "2026-12-16", "play-online/christmas-team-building-games/": "2026-12-10", "play-online/office-party-escape/": "2026-12-10", "play-online/reindeer-team-race/": "2026-12-10", "play-online/": "2026-12-16"}
urls.sort(key=lambda u: (u.count("/"), u))
pri = lambda u: "1.0" if u == "" else ("0.8" if u.count("/") == 1 else "0.7")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>{LASTMOD.get(u, '2026-11-22')}</lastmod><priority>{pri(u)}</priority></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
open(os.path.join(OUT, "ads.txt"), "w").write("google.com, pub-3238867925400297, DIRECT, f08c47fec0942fa0\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(OUT, "llms.txt"), "w").write(
    "# Christmas Escape Room\n\n> Christmas Escape Room (christmasescaperoom.co.uk) is a free UK website of Christmas escape room games to play online or print at home, plus free puzzle tools.\n\n"
    "## Games\n"
    f"- [The Missing Sleigh Key]({DOMAIN}/play-online/the-missing-sleigh-key/): free online Christmas escape room, 5 puzzles, 20–30 minutes, ages 8+, no download.\n"
    f"- [The Great Pudding Heist]({DOMAIN}/printable/the-great-pudding-heist/): free printable Christmas escape room, 5 clue cards, 30–45 minutes, ages 6+.\n\n"
    f"- [Christmas Eve escape room]({DOMAIN}/printable/christmas-eve/): printable bedtime game, ages 5–10, 20–30 minutes.\n"
    f"- [Boxing Day escape room]({DOMAIN}/printable/boxing-day/): printable family game, ages 8+, 30–45 minutes.\n"
    f"- [New Year's Eve escape room]({DOMAIN}/printable/new-years-eve/): printable countdown game, ages 10+, 30–45 minutes.\n"
    f"- [KS2 Christmas escape room]({DOMAIN}/printable/ks2-classroom/): classroom game for Years 3–6, 45–60 minutes.\n"
    f"- [10-minute Christmas escape room]({DOMAIN}/play-online/ten-minute-christmas-escape-room/): 3 quick online puzzles.\n"
    f"- [Christmas escape room without a printer]({DOMAIN}/play-online/no-printer-christmas-escape-room/)\n"
    f"- [Scrooge's Safe]({DOMAIN}/printable/scrooges-safe/): adults. [Elf Academy Final Exam]({DOMAIN}/printable/elf-academy-final-exam/): teens. [Rudolph's Lost Bells]({DOMAIN}/printable/rudolphs-lost-bells/): ages 3–5. [Christmas Memory Lane]({DOMAIN}/printable/christmas-memory-lane/): care homes. [Office Party Escape]({DOMAIN}/play-online/office-party-escape/): work teams. [Advent calendar]({DOMAIN}/printable/advent-calendar/).\n\n"
    f"- [Scrooge's Safe Online]({DOMAIN}/play-online/scrooges-safe-online/): free animated online escape room based on A Christmas Carol; 4 ghost puzzles (Caesar shift, pigpen, counting, bell memory), new safe every game, nightly safe, 3 difficulties, 8–15 minutes, ages 9+.\n"
    f"- [Escape Santa's Workshop]({DOMAIN}/play-online/escape-santas-workshop/): free point-and-click Christmas escape room, 3 rooms, inventory items, hints, easy/normal/hard modes, 15–30 minutes, ages 6+.\n"
    f"- [Reindeer Rescue: Team Race]({DOMAIN}/play-online/reindeer-team-race/): free Christmas team game for Microsoft Teams, Zoom and offices; unlimited teams with a free leaderboard.\n\n"
    f"- [Free Christmas team-building games for work]({DOMAIN}/play-online/christmas-team-building-games/): which online escape room to use on Microsoft Teams, Zoom, hybrid or in the office, with a 45-minute plan.\n\n"
    "## Tools\n"
    f"- [Christmas escape room builder]({DOMAIN}/tools/escape-room-builder/): make a custom printable escape room by age and hiding places.\n"
    f"- [Christmas cipher maker]({DOMAIN}/tools/christmas-cipher-maker/): pigpen, Caesar and number codes with printable key.\n"
    f"- [Escape room timer]({DOMAIN}/tools/escape-room-timer/): countdown with hint counter.\n"
    f"- [Certificate maker]({DOMAIN}/tools/certificate-maker/): printable 'You saved Christmas!' certificate.\n\n"
    f"\n## Valentine's Day\n"
    f"- [Free Valentine's Day escape rooms]({DOMAIN}/valentines/): hub of free Valentine's escape room games, online and printable.\n"
    f"- [Cupid's Heart Lock]({DOMAIN}/valentines/cupids-heart-lock/): free animated online Valentine's escape room set in a Paris chocolate shop; 4 puzzles, new box every game, nightly box, 3 difficulties, ages 8+.\n"
    f"- [Valentine's escape room for couples]({DOMAIN}/valentines/escape-room-for-couples/): free printable 'The Key to My Heart', 4 clue cards leading to a present, code 1402, 20-40 minutes.\n"
    f"- [Valentine's escape room for kids]({DOMAIN}/valentines/escape-room-for-kids/): free printable 'Cupid's Lost Arrows' for ages 5-9, home or KS1/KS2 classroom, code 214.\n"
    f"- [Galentine's escape room]({DOMAIN}/valentines/galentines-escape-room/): free printable party escape room for 3-8 friends, code 2143.\n"
    f"- [Valentine's treasure hunt clues]({DOMAIN}/valentines/treasure-hunt-clues/): 18 printable rhyming clues, 10 for kids and 8 for a partner.\n\n"
    f"## Easter\n"
    f"- [Free Easter escape rooms]({DOMAIN}/easter/): hub of free Easter escape rooms and egg hunt clues, online and printable. Easter Sunday 2027 is 28 March.\n"
    f"- [The Golden Egg]({DOMAIN}/easter/golden-egg/): free animated online Easter escape room in the Easter Bunny's burrow; 4 puzzles, new egg every game, daily egg, 3 difficulties, ages 6+.\n"
    f"- [Easter escape room for kids]({DOMAIN}/easter/escape-room-for-kids/): free printable 'The Easter Bunny's Lost Key' for ages 5-9, home or KS1/KS2 classroom, code 758.\n"
    f"- [Easter escape room for teens and adults]({DOMAIN}/easter/escape-room-for-teens-adults/): free printable 'The Great Easter Egg Heist' with Morse code, grid, algebra and logic, code 3241.\n"
    f"- [Easter egg hunt clues]({DOMAIN}/easter/egg-hunt-clues/): 20 printable rhyming clues, 12 indoor and 8 outdoor, ages 4-10.\n"
    f"- [Easter egg hunt clues for teens]({DOMAIN}/easter/egg-hunt-clues-for-teens/): 10 tricky printable clues with codes, anagrams and riddles.\n\n"
    "## Guides\n"
    f"- [How to make a Christmas escape room at home]({DOMAIN}/how-to/make-a-christmas-escape-room/)\n")
open(os.path.join(OUT, "404.html"), "w").write(open(os.path.join(OUT, "index.html")).read().replace("<head>", "<head>\n<base href=\"/\">", 1).replace("<title>", "<title>Page not found – ", 1).replace('content="index, follow, max-image-preview:large"', 'content="noindex"'))
print("\n".join(urls))
