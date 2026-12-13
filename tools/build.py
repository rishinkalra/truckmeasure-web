#!/usr/bin/env python3
"""Builds truckmeasure.rishinkalra.com into docs/ (GitHub Pages serves main:/docs).
  TM_CONTACT_EMAIL=<address> python3 tools/build.py
Every page shares the header, footer and store button below. Plain HTML and CSS, nothing loaded from other servers,
no analytics or cookies. The support address comes from TM_CONTACT_EMAIL; without it, pages point to the
repository's GitHub issues instead. When the app is live on the App Store, set LIVE = True and rebuild."""
import html
import json
import os
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
SITE = "https://truckmeasure.rishinkalra.com"
APP_ID = "6842328230"
LIVE = False  # in App Review; set True when it is on the App Store
STORE = f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129732472&ct=website&mt=8"
CONTACT = os.environ.get("TM_CONTACT_EMAIL", "").strip()
ISSUES = "https://github.com/rishinkalra/truckmeasure-web/issues/new"
UPDATED = "13 December 2026"
e = html.escape


def contact_sentence(subject):
    if CONTACT:
        return f'Write to <a href="mailto:{e(CONTACT)}?subject={subject}">{e(CONTACT)}</a>.'
    return f'<a href="{ISSUES}">Send us a message</a>.'


APPLE = ('<svg viewBox="0 0 384 512" aria-hidden="true"><path fill="currentColor" d="M318.7 268.7c-.2-36.7 16.4-64.4 '
         '50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 '
         '273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 '
         '90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 '
         '34.9-17.5 19.8-27.8 44.3-25.4 71.9 26.1 2 49.9-11.4 69.3-34.3z"/></svg>')


def store_button():
    if LIVE:
        return f'<a class="store" href="{STORE}">{APPLE}<span><small>Download on the</small>App Store</span></a>'
    return f'<span class="store soon">{APPLE}<span><small>Coming soon to the</small>App Store</span></span>'


NAV = [("/how-to-measure-truck-height/", "Measure truck height"),
       ("/truck-dimensions-for-navigation/", "Set up navigation"),
       ("/truck-height-converter/", "Metres to feet"),
       ("/support/", "Help")]


def page(path, title, description, body, schema=None, og_title=None, index=True):
    url = SITE + path
    nav = "".join(f'<a href="{href}"' + (' aria-current="page"' if href == path else "") + f">{e(label)}</a>"
                  for href, label in NAV)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
                 for s in (schema or []))
    itunes = f'<meta name="apple-itunes-app" content="app-id={APP_ID}">' if LIVE else ""
    head_link = f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description)}">
{head_link}<meta name="theme-color" content="#1B1E23">
<meta property="og:type" content="website"><meta property="og:site_name" content="Truck Measure">
<meta property="og:title" content="{e(og_title or title)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">{itunes}
<link rel="icon" href="/img/favicon-48.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/site.css">{ld}</head>
<body><header><div class="wrap bar"><a class="logo" href="/"><img src="/img/icon.png" alt="" width="34" height="34">Truck Measure</a>
<nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><p>Truck Measure gives a camera estimate, rounded up. Always check your vehicle papers and obey the signs on the road.</p>
<p><a href="/">Home</a> · <a href="/how-to-measure-truck-height/">How to measure truck height</a> · <a href="/truck-dimensions-for-navigation/">Truck dimensions for navigation</a> · <a href="/truck-height-converter/">Truck height in feet</a> · <a href="/support/">Help and contact</a> · <a href="/privacy/">Privacy</a></p>
<p>Made by <a href="https://rishinkalra.com/apps/">Rishin Kalra</a>.</p></div></footer></body></html>
"""
    out = DOCS / "index.html" if path == "/" else DOCS / path.strip("/") / "index.html"
    if path == "/404.html":
        out = DOCS / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return url


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in items]}


def faq_html(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)


APP_SCHEMA = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Truck Measure",
              "operatingSystem": "iOS 17 or later", "applicationCategory": "TravelApplication",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "image": f"{SITE}/img/icon.png", "url": SITE + "/",
              "description": "Measure a truck's height, width and length with the iPhone camera, then enter them "
                             "in a truck navigation app so it can route around low bridges and narrow roads."}
if LIVE:
    APP_SCHEMA["downloadUrl"] = f"https://apps.apple.com/app/id{APP_ID}"

# ------------------------------------------------------------------ home
HOME_FAQ = [
    ("Why does my truck navigation app need my truck's height?",
     "Truck navigation apps avoid low bridges, tunnels, narrow lanes and length limits only if they know the size of "
     "your vehicle. If the height in the app is too low, it can send you under a bridge you won't fit beneath. If it is "
     "too high, it sends you on long detours you didn't need."),
    ("How does Truck Measure work?",
     "It uses your iPhone's camera and motion sensors, the same augmented reality technology as Apple's Measure app. "
     "You mark three corners of the truck on the ground to get its length and width, then aim at the highest point of "
     "the roof to get its height."),
    ("How accurate is it?",
     "It is a camera estimate, so it is never as exact as a tape measure. Truck Measure keeps the tallest height you "
     "record, rounds every number up and adds a 10 cm safety margin to the height. Good light, flat ground and "
     "standing at the distance the app suggests all help. Always check the result against your vehicle papers."),
    ("What about things on the roof?",
     "Aim at the very highest point: an air conditioner, a wind deflector, a roof box or the top of the load. Something "
     "set back from the edge you can see may be higher, so step back and check from the side too."),
    ("Which iPhones does it work on?",
     "Any iPhone that runs iOS 17 or later. It works without an internet connection."),
    ("Does it work for vans, camper vans, caravans and buses?",
     "Yes. Anything you can walk around and see the top of: lorries, trailers, box trucks, vans, camper vans, motorhomes, "
     "caravans, buses and tractors."),
    ("Metres or feet?",
     "Both. Switch between metres and feet and inches on the result. Bridge signs often show both, and navigation "
     "apps ask in one or the other."),
    ("Is my data uploaded anywhere?",
     "No. There is no account and no tracking. Your trucks, number plates and photos stay on your phone."),
]

home = f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="kicker">For truck, van and camper drivers</p>
<h1>Know your truck's height before the bridge.</h1>
<p class="lead">Truck Measure uses your iPhone camera to measure your vehicle's <b>height, width and length</b>, so you can enter them in your truck navigation app and be routed around low bridges and narrow roads.</p>
<div class="cta">{store_button()}<span class="muted">For iPhone. No account, no ads.</span></div>
</div><img class="phone" src="/img/result.jpg" alt="Truck Measure result: height 4.10 metres, width 2.55 metres, length 16.50 metres" width="300" height="652"></div></section>

<section class="wrap problem"><h2>The number that matters most is the one you're least sure of</h2>
<div class="cols"><div><p>A truck navigation app is only as safe as the vehicle profile you give it. Ask it to avoid a 4.2 m bridge and it will, but only if it knows your truck is 4.3 m tall.</p>
<p>The trouble is, few drivers know their vehicle's real height. The brochure number doesn't include the body that was built on later, the air conditioner on the roof, the wind deflector, the camper conversion or today's load. And climbing up with a tape measure is awkward and unsafe.</p></div>
<div><p>So people guess. Guess low and you risk a bridge strike: a damaged vehicle, a blocked road, and sometimes worse. Guess high and the app sends you on detours you never needed.</p>
<p><b>Truck Measure gives you the three numbers your navigation app asks for, measured on the vehicle in front of you, in a couple of minutes, without leaving the ground.</b></p></div></div></section>

<section class="band"><div class="wrap"><h2>How it works</h2><ol class="steps">
<li><img class="phone" src="/img/corner2.jpg" alt="Marking the rear corner of a truck on the ground; length so far 16.42 metres" width="300" height="652" loading="lazy"><h3>1. Walk round and mark three corners</h3><p>Aim the circle at the ground under each corner. A small map of the truck shows which corner comes next. That gives the length and the width.</p></li>
<li><img class="phone" src="/img/height.jpg" alt="Aiming the cross at the top of the truck; height 3.97 metres, at a good distance" width="300" height="652" loading="lazy"><h3>2. Aim at the very top</h3><p>Step back until the app says you're at a good distance, line the cross up with the highest point and tap Record. Record a few times; the tallest is kept.</p></li>
<li><img class="phone" src="/img/home.jpg" alt="My trucks: two saved trucks with number plates, photos and their sizes" width="300" height="652" loading="lazy"><h3>3. Save it, copy it, share it</h3><p>Save the truck with its name, number plate and a photo. Copy all three numbers in one tap and paste them into your navigation app's vehicle profile.</p></li>
</ol></div></section>

<section class="wrap"><h2>What you get</h2><div class="grid">
<div class="card"><h3>Height first, with a safety margin</h3><p>The height is shown biggest, rounded up, with 10 cm added. Re-measure it any time.</p></div>
<div class="card"><h3>Width and length</h3><p>Measured from the corners on the ground, so mirrors and overhangs above don't confuse it.</p></div>
<div class="card"><h3>Metres or feet</h3><p>Switch on the result. Feet and inches, the way bridge signs show them.</p></div>
<div class="card"><h3>My trucks</h3><p>Keep every vehicle you drive with its number plate and photo. Copy its size whenever you need it.</p></div>
<div class="card"><h3>Guided, step by step</h3><p>Tells you where to stand, what to aim at, and when the camera has lost its place.</p></div>
<div class="card"><h3>Private</h3><p>No account and no tracking. Everything stays on your phone, and it works offline.</p></div>
</div></section>

<section class="wrap"><h2>Then enter it in your navigation app</h2>
<p>Most truck, caravan and motorhome navigation apps have a vehicle profile that asks for height, width and length, often with weight and axles too. Paste the numbers from Truck Measure there. The guide <a href="/truck-dimensions-for-navigation/">truck dimensions for navigation</a> explains each field and why to round up. Need the height in feet for a bridge sign? Use the <a href="/truck-height-converter/">truck height converter</a>.</p></section>

<section class="wrap"><h2>Questions</h2>{faq_html(HOME_FAQ)}
<div class="cta">{store_button()}<span class="muted">For iPhone with iOS 17 or later.</span></div></section>
"""
urls = [page("/", "Truck Measure: Measure Truck Height, Width & Length with Your iPhone",
             "Measure your truck's height, width and length with your iPhone camera, then enter them in your truck "
             "navigation app to avoid low bridges and narrow roads. No account, no ads.",
             home, [APP_SCHEMA, faq_schema(HOME_FAQ)], og_title="Truck Measure: know your truck's height before the bridge")]

# ------------------------------------------------------------------ guide: height
HEIGHT_FAQ = [
    ("Where do I measure a truck's height from?",
     "From the ground to the highest fixed point of the vehicle with its load: usually the top of the body, the "
     "air conditioner, a wind deflector, a roof rack or the top of the load."),
    ("Does the height change when the truck is loaded?",
     "It can. Suspension sits lower under load, but the load itself can stick out above the body. Measure the way you "
     "will drive, and measure again when the load or the body changes."),
    ("How much room should I leave under a bridge?",
     "Never try a bridge with a signed height lower than your vehicle. Truck Measure adds a 10 cm safety margin to the "
     "height it measures; put that rounded-up number in your navigation app."),
]
height = f"""
<article class="wrap article"><p class="kicker">Guide</p><h1>How to measure your truck's height</h1>
<p class="lead">Your truck's height is the most important number in your navigation app, and the easiest one to get wrong. Here are three ways to find it, and what to check before a low bridge.</p>

<h2>1. Check the papers, then check the truck</h2>
<p>Your vehicle documents, the manufacturer's data sheet or a height plate in the cab often give a height. Treat it as a starting point. It usually describes the vehicle as it left the factory, not with the body, roof equipment and load it has today.</p>
<p>Anything added on top raises the real height: a box body or fridge unit, an air conditioner, a wind deflector over the cab, a roof rack, ladders, beacons, a camper conversion, or a load that sits higher than the sides.</p>

<h2>2. Measure it with a tape</h2>
<p>A tape measure is exact, but you need to reach the top. Park on level ground, lay a straight edge such as a long spirit level flat across the highest point, and measure from the ground up to it. Never climb on the vehicle without proper steps and someone with you.</p>

<h2>3. Measure it with your iPhone camera</h2>
<p><a href="/">Truck Measure</a> measures the height without leaving the ground:</p>
<ol><li>Park on flat, open ground in good light.</li>
<li>Mark three corners on the ground: a front corner, the rear corner on the same side, and the other rear corner. That gives the length and width, and tells the app where the truck stands.</li>
<li>Step back. The app tells you when you're at a good distance, usually several metres away.</li>
<li>Line the cross up with the highest point and tap <b>Record</b>. Record from a couple of places; the tallest reading is kept.</li>
<li>Tap <b>Done</b>. The height is rounded up and 10 cm is added for safety.</li></ol>
<figure><img class="phone" src="/img/height.jpg" alt="Measuring a truck's height with the iPhone camera: 3.97 metres, at a good distance" width="300" height="652" loading="lazy"></figure>
<p>A camera measurement is an estimate. If the result is very different from your papers, measure again, and when in doubt use the higher number.</p>

<h2>Before a low bridge</h2>
<ul><li>Know your height in both metres and feet. Bridge signs often show both; the <a href="/truck-height-converter/">metres to feet converter</a> helps.</li>
<li>Put the height in your navigation app's vehicle profile, rounded up. See <a href="/truck-dimensions-for-navigation/">truck dimensions for navigation</a>.</li>
<li>Write it on a label in the cab where you can see it.</li>
<li>Measure again whenever the body, roof equipment or kind of load changes.</li></ul>

<h2>Questions</h2>{faq_html(HEIGHT_FAQ)}
<div class="cta">{store_button()}</div></article>
"""
urls.append(page("/how-to-measure-truck-height/", "How to Measure Your Truck's Height (Tape or iPhone Camera)",
                 "Three ways to find your truck's real height: the papers, a tape measure, or your iPhone camera. "
                 "What changes the height, and what to check before a low bridge.",
                 height, [faq_schema(HEIGHT_FAQ)]))

# ------------------------------------------------------------------ guide: navigation
NAV_FAQ = [
    ("Do ordinary car maps route around low bridges?",
     "Usually not: car navigation doesn't ask for your vehicle's height. Use a navigation app made for trucks, caravans "
     "or motorhomes, which has a vehicle profile."),
    ("Should I round my truck's dimensions up or down?",
     "Always up. A navigation app uses your numbers to decide what you fit under and through, so a little too big is "
     "safe and a little too small is not."),
    ("Do I include the mirrors in the width?",
     "Follow what your app asks. Most use the body width without mirrors, like width signs on the road. Truck Measure "
     "measures the body from the corners on the ground, so mirrors are not included."),
]
nav = f"""
<article class="wrap article"><p class="kicker">Guide</p><h1>Truck dimensions for navigation: what to enter and why</h1>
<p class="lead">Truck navigation apps can steer you away from low bridges, narrow streets and length limits, but only if your vehicle profile is right. Here's what each field means.</p>

<h2>Why the vehicle profile matters</h2>
<p>Car navigation doesn't know how big your vehicle is, so it can happily route a 4 m truck under a 3.6 m bridge. Truck, caravan and motorhome navigation apps ask for your vehicle's size and use it to plan a route you can actually drive. A wrong number undoes the whole point.</p>

<h2>The fields, one by one</h2>
<dl>
<dt>Height</dt><dd>From the ground to the highest point, including anything on the roof and the load. This protects you from bridge strikes, so it's the one to get right. Round up.</dd>
<dt>Width</dt><dd>The widest part of the body, usually without mirrors. Used for narrow lanes, width-restricted roads and bridges.</dd>
<dt>Length</dt><dd>Front bumper to rear, including the trailer for an articulated vehicle or a towed caravan. Used for length limits, tight turns and some ferries.</dd>
<dt>Weight and axles</dt><dd>From your vehicle papers or a weighbridge. Truck Measure doesn't measure weight.</dd>
</dl>

<h2>Get the three sizes in a couple of minutes</h2>
<p><a href="/">Truck Measure</a> measures height, width and length with your iPhone camera. It rounds them up, adds a safety margin to the height, and copies all three in one tap so you can paste them into your navigation app.</p>
<figure><img class="phone" src="/img/result.jpg" alt="Height 4.10 m, width 2.55 m and length 16.50 m, ready to copy" width="300" height="652" loading="lazy"></figure>

<h2>Keep it up to date</h2>
<ul><li>Drive more than one vehicle? Make a profile for each, and switch when you change trucks. Truck Measure keeps each one with its number plate under My trucks.</li>
<li>Changed the body, the roof equipment or the kind of load? Measure again.</li>
<li>Your navigation app is a guide, not a guarantee. Road signs always come first.</li></ul>

<h2>Questions</h2>{faq_html(NAV_FAQ)}
<div class="cta">{store_button()}</div></article>
"""
urls.append(page("/truck-dimensions-for-navigation/", "Truck Dimensions for Navigation Apps: Height, Width, Length",
                 "What to enter in your truck navigation app's vehicle profile: height, width and length explained, why "
                 "to round up, and how to measure them with your iPhone.",
                 nav, [faq_schema(NAV_FAQ)]))

# ------------------------------------------------------------------ converter
HEIGHTS = [3.0, 3.2, 3.4, 3.5, 3.6, 3.8, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.8, 5.0]


def ft_in_up(metres):
    inches = metres / 0.0254
    whole = int(inches) if abs(inches - round(inches)) < 1e-9 else int(inches) + 1
    return whole // 12, whole % 12


rows = "".join(f"<tr><td>{m:.2f} m</td><td>{ft_in_up(m)[0]} ft {ft_in_up(m)[1]} in</td></tr>" for m in HEIGHTS)
conv = f"""
<article class="wrap article"><p class="kicker">Tool</p><h1>Truck height converter: metres to feet and inches</h1>
<p class="lead">Bridge signs show heights in metres, in feet and inches, or both. Convert your truck's height either way. The answer is always rounded <b>up</b>, so it's never lower than your truck.</p>
<div class="converter">
<label>Metres<input id="m" type="number" inputmode="decimal" step="0.01" min="0" value="4.10"></label>
<span class="eq">=</span>
<label>Feet<input id="ft" type="number" inputmode="numeric" min="0" value="13"></label>
<label>Inches<input id="in" type="number" inputmode="numeric" min="0" max="11" value="6"></label>
</div>
<p class="muted" id="note">4.10 m is 13 ft 5.4 in, rounded up to 13 ft 6 in.</p>
<h2>Common truck heights</h2>
<table><thead><tr><th>Metres</th><th>Feet and inches (rounded up)</th></tr></thead><tbody>{rows}</tbody></table>
<p>One foot is exactly 0.3048 m, and one inch is 2.54 cm.</p>
<h2>Don't know your height yet?</h2>
<p>Measure it with your iPhone camera using <a href="/">Truck Measure</a>, or read <a href="/how-to-measure-truck-height/">how to measure your truck's height</a>.</p>
<div class="cta">{store_button()}</div></article>
<script>
const m=document.getElementById('m'),ft=document.getElementById('ft'),inch=document.getElementById('in'),note=document.getElementById('note');
function fromM(){{const v=parseFloat(m.value);if(!(v>=0))return;const total=v/0.0254,t=Math.ceil(total-1e-9);ft.value=Math.floor(t/12);inch.value=t%12;
note.textContent=v.toFixed(2)+' m is '+Math.floor(total/12)+' ft '+(total%12).toFixed(1)+' in, rounded up to '+Math.floor(t/12)+' ft '+(t%12)+' in.'}}
function fromFt(){{const f=parseFloat(ft.value)||0,i=parseFloat(inch.value)||0,v=(f*12+i)*0.0254;m.value=(Math.ceil(v*100-1e-9)/100).toFixed(2);
note.textContent=f+' ft '+i+' in is '+v.toFixed(3)+' m, rounded up to '+m.value+' m.'}}
m.addEventListener('input',fromM);ft.addEventListener('input',fromFt);inch.addEventListener('input',fromFt);
</script>
"""
urls.append(page("/truck-height-converter/", "Truck Height Converter: Metres to Feet and Inches",
                 "Convert a truck's height between metres and feet and inches, rounded up for low bridges, with a "
                 "table of common truck heights from 3 m to 5 m.", conv))

# ------------------------------------------------------------------ support
support_body = f"""
<h1>Help and contact</h1>
<p class="lead">Something not working, or an idea to make Truck Measure better? {contact_sentence("Truck%20Measure")} Please say which iPhone you have and what you were measuring.</p>
<h2>Tips for a good measurement</h2>
<ul><li>Flat, open ground and daylight work best. The camera needs to see some texture on the ground.</li>
<li>Move the phone slowly. If you see "Lost my place", move it gently from side to side until it finds its place again.</li>
<li>Aim at the ground directly under each corner, not at the body.</li>
<li>For the height, step back until the app says you're at a good distance, and aim at the highest point. Record from more than one place.</li>
<li>Made a mistake? Tap the undo button to go back one step, or Re-measure height on the result.</li></ul>
<h2>Common questions</h2>{faq_html(HOME_FAQ)}
<p>Read the <a href="/privacy/">privacy policy</a>.</p>"""
urls.append(page("/support/", "Help and Contact | Truck Measure",
                 "Help with Truck Measure: tips for measuring your truck's height, width and length, answers to common "
                 "questions, and how to contact us.", f'<article class="wrap article">{support_body}</article>',
                 [faq_schema(HOME_FAQ)]))

# ------------------------------------------------------------------ privacy
privacy = f"""
<article class="wrap article"><h1>Privacy policy</h1>
<p class="lead">Truck Measure is built so that nothing about you or your trucks leaves your phone.</p>
<p class="muted">Last updated: {UPDATED}</p>
<h2>We do not collect any data</h2>
<p>Truck Measure has no accounts, ads, analytics or tracking, and it sends nothing over the internet. It works with no connection at all.</p>
<h2>Camera</h2>
<p>The camera is used to measure your vehicle, and to take a photo of it if you choose. Measuring happens on your phone. The camera picture is not recorded or saved, except a photo you take on purpose for a saved truck.</p>
<h2>Saved trucks and photos</h2>
<p>The names, number plates, sizes and photos you save are stored only inside the app on your phone. They are never uploaded, sold or shared. When you choose a photo from your library, the app receives only that photo. Saved trucks are deleted when you delete them in the app or delete the app. If you back up your phone with Apple, the app's data may be included in that backup, under your own account.</p>
<h2>Copy and share</h2>
<p>When you tap Copy or Share, the sizes are put on your clipboard or handed to the app you choose. Nothing is sent anywhere else.</p>
<h2>Test versions</h2>
<p>If you are trying an early version through Apple's TestFlight, Apple shares crash reports and any feedback or screenshots you choose to send with the developer. That is handled by Apple, not by the app.</p>
<h2>Children</h2>
<p>Truck Measure is not directed at children. Because no personal information is collected, none is collected from children.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted at this address with a new date.</p>
<h2>Contact</h2>
<p>{contact_sentence("Truck%20Measure%20privacy")}</p>
<p class="muted">About this website: truckmeasure.rishinkalra.com has no analytics, cookies or tracking, and loads nothing from other companies' servers. It is hosted on GitHub Pages, which sees standard web requests such as your IP address.</p></article>
"""
urls.append(page("/privacy/", "Privacy Policy | Truck Measure",
                 "Truck Measure collects no data. Your trucks, number plates and photos stay on your phone.", privacy))

# ------------------------------------------------------------------ 404, robots, sitemap
page("/404.html", "Page not found | Truck Measure", "This page isn't here.",
     '<article class="wrap article"><h1>That page isn\'t here</h1><p class="lead"><a href="/">Go to the home page</a> '
     'or <a href="/support/">get help</a>.</p></article>', index=False)
(DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"<url><loc>{u}</loc><lastmod>2026-12-13</lastmod></url>\n" for u in urls)
                                  + "</urlset>\n")
(DOCS / "CNAME").write_text("truckmeasure.rishinkalra.com\n")
(DOCS / ".nojekyll").write_text("")
print("contact:", "email from TM_CONTACT_EMAIL" if CONTACT else "GitHub issues (TM_CONTACT_EMAIL not set)")
print("\n".join(urls))
