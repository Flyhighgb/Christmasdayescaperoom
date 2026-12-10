"""Christmas team-building games hub for work: Teams, Zoom, hybrid and office."""
from layout import page, faq_html, faq_schema, spec_table, article_schema, byline, DOMAIN

PATH = "play-online/christmas-team-building-games/"


def build():
    faq = [
        ("What is a good free Christmas team-building game for work?", "A free online Christmas escape room works well: teams of 2–6 solve festive puzzles together in 20–30 minutes on a laptop or over Microsoft Teams or Zoom. Our Office Party Escape and Reindeer Rescue: Team Race need no sign-up, booking or payment."),
        ("How do we run a Christmas team-building game on Microsoft Teams?", "Post the game link in the meeting chat, split people into breakout rooms of 2–6, and have one person in each room share their screen. When teams finish, bring everyone back to the main meeting to compare times. Reindeer Rescue adds a free leaderboard for ranking every team."),
        ("How many people can play?", "Any number. Split into teams of 2–6. For up to about 5 teams, compare finishing times by hand with The Office Party Escape; for bigger groups, use Reindeer Rescue: Team Race, whose free leaderboard ranks every team from the finish codes pasted in the chat."),
        ("How long should a work Christmas game take?", "Allow 45 minutes: 5 minutes to explain and form teams, 20–30 minutes to play, and 10 minutes for results and prizes. For a quick icebreaker, the 10-Minute Workshop Escape takes about 10 minutes."),
        ("Do hybrid teams work, with some people in the office and some at home?", "Yes. Mix office and remote people in each team, put each team in its own Teams or Zoom breakout room, and let office players join from their own laptops. Everyone sees the same puzzles at the same time."),
        ("Are these games really free for companies?", "Yes. There is no charge, no account and no booking for any office, school or club. Paid hosted virtual Christmas events often cost hundreds of pounds; these run themselves."),
    ]
    games = [
        ("Reindeer Rescue: Team Race", "play-online/reindeer-team-race/", "Big groups, Teams & Zoom", "Unlimited teams of 2–6", "20–30 min", "6 reindeer puzzles, finish codes and a free leaderboard for the host"),
        ("The Office Party Escape", "play-online/office-party-escape/", "Small teams, any office", "Teams of 2–6", "20–30 min", "5 office-themed puzzles: inbox, desk phone, spreadsheet, food rota, keypad"),
        ("The 10-Minute Workshop Escape", "play-online/ten-minute-christmas-escape-room/", "Quick icebreaker", "1–6", "10 min", "3 quick puzzles to start a meeting or party"),
        ("The Missing Sleigh Key", "play-online/the-missing-sleigh-key/", "Mixed ages, easier", "1–6", "20–30 min", "5 festive locks; good for family-friendly work events"),
        ("Scrooge’s Safe", "printable/scrooges-safe/", "In the office, on paper", "2–6", "45–60 min", "Printable, harder puzzle hunt based on A Christmas Carol"),
    ]
    rows = "".join(f'<tr><td><a href="{{R}}{p}index.html"><strong>{n}</strong></a></td><td>{best}</td><td>{pl}</td><td>{t}</td><td>{d}</td></tr>' for n, p, best, pl, t, d in games)
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Work Christmas parties · Free</p>
<h1>Free Christmas team-building games for work: Teams, Zoom and the office</h1>
{byline().replace("2026-11-22", "2026-12-10").replace("22 November 2026", "10 December 2026")}
<p class="answer">The easiest free Christmas team-building activity for work is an online escape room. Split staff into teams of 2–6, share one link on Microsoft Teams, Zoom or in the office, and race through festive puzzles in 20–30 minutes. These games need no sign-up, booking or payment and work for any number of teams.</p>
{spec_table([("Group size", "Any number, in teams of 2–6"), ("Time", "45 minutes including intro and results (10-minute option available)"), ("Works on", "Microsoft Teams, Zoom, Google Meet, hybrid or in the office"), ("You need", "One laptop, tablet or phone per team"), ("Cost", "Free: no account, booking or host needed")])}

<h2>Which game should we play?</h2>
<table class="compare"><thead><tr><th>Game</th><th>Best for</th><th>Players</th><th>Time</th><th>What it is</th></tr></thead><tbody>{rows}</tbody></table>
<p><strong>Quick rule:</strong> more than 5 teams, use <a href="{{R}}play-online/reindeer-team-race/index.html">Reindeer Rescue</a> for its leaderboard. Smaller office, use <a href="{{R}}play-online/office-party-escape/index.html">The Office Party Escape</a>.</p>

<h2>How to run it on Microsoft Teams or Zoom</h2>
<ol class="steps">
<li><strong>Before the meeting:</strong> choose a game and open its page to check it loads on your work laptop.</li>
<li><strong>Start the call</strong> and post the game link in the meeting chat.</li>
<li><strong>Create breakout rooms</strong> of 2–6 people. In each room, one person opens the game and shares their screen.</li>
<li><strong>Say “Go!”</strong> and put the <a href="{{R}}tools/escape-room-timer/index.html">escape room timer</a> on your own shared screen.</li>
<li><strong>Bring everyone back</strong> when teams finish, compare times (or paste finish codes into the Reindeer Rescue leaderboard) and announce the winners.</li>
<li><strong>Print certificates</strong> for the winning team with the <a href="{{R}}tools/certificate-maker/index.html">certificate maker</a>.</li>
</ol>

<h2>A simple 45-minute plan</h2>
<table class="compare"><thead><tr><th>Time</th><th>What happens</th></tr></thead><tbody>
<tr><td>0–5 min</td><td>Welcome, explain the rules, form teams</td></tr>
<tr><td>5–35 min</td><td>Teams play in breakout rooms or at their desks</td></tr>
<tr><td>35–45 min</td><td>Results, podium, certificates and prizes</td></tr>
</tbody></table>

<h2>In the office or hybrid</h2>
<ul>
<li><strong>In the office:</strong> one laptop per table, the timer on the meeting-room screen, and teams shout when they escape.</li>
<li><strong>Hybrid:</strong> mix office and remote people in each team so everyone joins the same breakout room from their own laptop.</li>
<li><strong>Prefer paper?</strong> Print <a href="{{R}}printable/scrooges-safe/index.html">Scrooge’s Safe</a> and run two copies as a race.</li>
</ul>

<h2>Prize ideas that cost nothing</h2>
<ul><li>First pick from the Secret Santa pile</li><li>Leave 30 minutes early on the last day</li><li>Choose the Christmas playlist for the office</li><li>A printed “You saved Christmas!” certificate for the desk</li></ul>
{faq_html(faq)}
</div>"""
    page(PATH, "Free Christmas Team-Building Games for Work (Teams & Zoom)",
         "Free Christmas team-building games for work: online escape rooms for Microsoft Teams, Zoom, hybrid and office parties. Any group size, 20–30 minutes, no sign-up.",
         body, crumbs=[("Play online", "play-online/"), ("Christmas team-building games", PATH)],
         schema=[article_schema(PATH, "Free Christmas team-building games for work", "Online escape rooms for Teams, Zoom and office Christmas parties."), faq_schema(faq)],
         active="Play online", og_image="assets/og/christmas-team-building-games.png")
