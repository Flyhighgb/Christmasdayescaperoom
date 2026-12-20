import asyncio, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = (ROOT / 'docs').as_uri()
from playwright.async_api import async_playwright
ITEMS=[("default","Free Christmas escape rooms","Play online or print at home","🎄🔑"),
("the-missing-sleigh-key","The Missing Sleigh Key","Free online Christmas escape room · Ages 8+ · 20–30 min","🔑🎅"),
("office-party-escape","The Office Party Escape","Free online team game for work Christmas parties","🥧🎉"),
("the-great-pudding-heist","The Great Pudding Heist","Free printable Christmas escape room · Ages 6+","🍮🧝"),
("scrooges-safe","Scrooge’s Safe","Free printable Christmas escape room for adults","🗝️🕯️"),
("elf-academy-final-exam","Elf Academy Final Exam","Christmas escape room for teenagers · Free printable","🎓🧝"),
("rudolphs-lost-bells","Rudolph’s Lost Bells","Picture escape room for toddlers · Ages 3–5","🔔🦌"),
("christmas-memory-lane","Christmas Memory Lane","Large-print escape room for care homes","☕🎁"),
("advent-calendar","Escape Room Advent Calendar","24 free printable puzzles · 1–24 December","📅⭐"),
("christmas-riddles-with-answers","30 Christmas Riddles","With answers · for kids, teens and adults","❓🎄"),
("christmas-eve","Christmas Eve Escape Room","A bedtime mission that ends under the pillow","🌙🎅"),
("boxing-day","Boxing Day Escape Room","The Leftovers Lockdown · Ages 8+","🍫🦃"),
("new-years-eve","New Year’s Eve Escape Room","Countdown to Midnight · Free printable","🕛🎉"),
("ks2-classroom","KS2 Christmas Escape Room","Times tables, adjectives and fractions · Years 3–6","🏫🧝"),
("ten-minute-christmas-escape-room","10-Minute Christmas Escape Room","Three quick puzzles · Free to play online","⏱️🎄"),
("no-printer-christmas-escape-room","No Printer? No Problem","Christmas escape rooms you can play without printing","📱✏️"),
("escape-room-builder","Christmas Escape Room Builder","Make your own in 2 minutes · Free","🧩🎁"),
("reindeer-team-race","Reindeer Rescue: Team Race","Free Christmas team game for Microsoft Teams & Zoom","🦌🏁"),
("christmas-team-building-games","Christmas Team-Building Games","Free for work · Teams, Zoom & the office","🎄🤝"),
("escape-santas-workshop","Escape Santa’s Workshop","Free point-and-click escape room · 3 rooms","🛷🎁"),
("scrooges-safe-online","Scrooge’s Safe Online","Animated Christmas Carol escape room · free","🕯️🔐"),
("valentines","Free Valentine’s Escape Rooms","Online & printable · couples, kids, friends","💘🔐","v"),
("cupids-heart-lock","Cupid’s Heart Lock","Free online Valentine’s escape room","💘🍫","v"),
("escape-room-for-couples","The Key to My Heart","Valentine’s escape room for couples · printable","🔐🎁","v"),
("escape-room-for-kids","Cupid’s Lost Arrows","Valentine’s escape room for kids · printable","🏹💗","v"),
("galentines-escape-room","The Galentine’s Heist","Escape room for friends · printable","🥂💅","v"),
("treasure-hunt-clues","Valentine’s Treasure Hunt Clues","18 printable rhyming riddles","🗺️💌","v"),
("easter","Free Easter Escape Rooms","Online & printable · plus egg hunt clues","🐰🥚","e"),
("easter-golden-egg","The Golden Egg","Free online Easter escape room","🥚✨","e"),
("easter-escape-room-kids","The Easter Bunny’s Lost Key","Easter escape room for kids · printable","🐰🔐","e"),
("easter-escape-room-teens","The Great Easter Egg Heist","Easter escape room for teens & adults","🕵️🥚","e"),
("easter-egg-hunt-clues","Easter Egg Hunt Clues","20 printable rhyming riddles","🧺🐣","e"),
("easter-egg-hunt-clues-teens","Easter Egg Hunt Clues for Teens","10 tricky printable riddles","🧩🥚","e")]
def html(t,sub,emo,w,h,th=""):
    big = h>w
    bg = "radial-gradient(900px 500px at 80% 0%,#a8284e,transparent 60%),#3a0a20" if th=="v" else "radial-gradient(900px 500px at 80% 0%,#6a5aa8,transparent 60%),#2a1f45" if th=="e" else "radial-gradient(900px 500px at 80% 0%,#1f5a49,transparent 60%),#0c2a22"
    acc = "#ffb3c6" if th=="v" else "#ffe59a" if th=="e" else "#c9a24a"
    pill = "#d4243e" if th=="v" else "#e8743b" if th=="e" else "#b3263a"
    return f"""<html><body style="margin:0;width:{w}px;height:{h}px;background:{bg};font-family:Georgia,serif;color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 70px;box-sizing:border-box;position:relative;overflow:hidden">
<div style="position:absolute;inset:0;opacity:.35;background-image:radial-gradient(#fff 1.4px,transparent 1.7px),radial-gradient(#fff 1px,transparent 1.3px);background-size:90px 90px,140px 140px;background-position:0 0,40px 60px"></div>
<div style="position:relative">
<div style="font-size:{170 if big else 110}px;line-height:1.1">{emo}</div>
<div style="font:700 {26 if big else 22}px system-ui;letter-spacing:.14em;color:{acc};margin:20px 0 10px">FREE · NO SIGN-UP</div>
<div style="font-weight:700;font-size:{96 if big else 72}px;line-height:1.05">{t}</div>
<div style="font:400 {40 if big else 32}px system-ui;color:#e9e1cf;margin-top:24px;line-height:1.3">{sub}</div>
<div style="margin-top:{60 if big else 36}px;display:inline-block;background:{pill};padding:14px 26px;border-radius:999px;font:600 {32 if big else 26}px system-ui">christmasescaperoom.co.uk</div>
</div></body></html>"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None,args=['--no-sandbox'])
    pg=await b.new_page()
    import sys
    only=sys.argv[1:]
    for it in ITEMS:
      slug,t,sub,e=it[:4];th=it[4] if len(it)>4 else ''
      if only and slug not in only: continue
      for w,h,folder in [(1200,630,'og'),(1000,1500,'pins')]:
        await pg.set_viewport_size({'width':w,'height':h});await pg.set_content(html(t,sub,e,w,h,th))
        await pg.screenshot(path=f'{ROOT}/docs/assets/{folder}/{slug}.png')
    await b.close()
asyncio.run(main())
