from layout import page, DOMAIN

UPDATED = "14 December 2026"


def build():
    body = f"""
<div class="wrap narrow">
<h1>Privacy and cookies</h1>
<p class="byline">Last updated {UPDATED}</p>
<p class="answer">Christmas Escape Room doesn’t ask you to sign up and doesn’t collect your name or email to play. We show ads from Google AdSense to keep the games free. Visitors in the UK and EU are asked first, through Google’s consent message, before ad cookies are used, and you can change your choice at any time.</p>

<h2>Who we are</h2>
<p>This website, christmasescaperoom.co.uk, is run by Paul (“we”, “us”). For any privacy question or request, email <strong>hello@christmasescaperoom.co.uk</strong>.</p>

<h2>What we collect, and why</h2>
<table class="compare"><thead><tr><th>What</th><th>Why</th><th>Legal basis (UK GDPR)</th></tr></thead><tbody>
<tr><td><strong>Nothing to play the games.</strong> No accounts, no sign-up, no email needed.</td><td>–</td><td>–</td></tr>
<tr><td><strong>Ad cookies and similar technology</strong> from Google</td><td>To show and measure ads that help pay for the free games</td><td>Your consent (UK and EU visitors)</td></tr>
<tr><td><strong>Technical data</strong> (such as your IP address and browser type) received by the services that deliver the site</td><td>To deliver web pages and fonts, and to keep the site secure</td><td>Legitimate interests</td></tr>
<tr><td><strong>Emails you send us</strong></td><td>To reply to you</td><td>Legitimate interests</td></tr>
</tbody></table>

<h2>Cookies and browser storage</h2>
<table class="compare"><thead><tr><th>Name</th><th>Set by</th><th>Purpose</th><th>Needs consent?</th></tr></thead><tbody>
<tr><td><code>cer-last</code>, <code>rr-room</code></td><td>This site (stored in your browser)</td><td>Fills in your game name and time on the certificate maker, and remembers a host’s room code. Never sent to us.</td><td>No (a feature you asked for)</td></tr>
</tbody></table>
<table class="compare"><tbody><tr><td>Advertising cookies</td><td>Google AdSense and the advertisers it works with</td><td>Showing ads, limiting repeats and measuring results</td><td><strong>Yes</strong>, for UK and EU visitors, through Google’s consent message</td></tr></tbody></table>
<p>Google’s consent message lets you accept or refuse ad cookies, and to change your choice later use the “Privacy and cookie settings” link Google shows on the page. If you refuse, Google may still show non-personalised ads, which use limited data. Read <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from sites that use its services</a>. You can also clear cookies in your browser settings.</p>

<h2>Services we use</h2>
<ul>
<li><strong>GitHub Pages</strong> hosts the website and processes technical data such as IP addresses to deliver pages.</li>
<li><strong>Cloudflare</strong> manages our domain name (DNS).</li>
<li><strong>Google Fonts</strong> supplies the heading font, so your browser connects to Google’s servers.</li>
<li><strong>Google AdSense</strong> serves ads and handles ad consent for visitors in the UK and EU.</li>
<li><strong>Amazon Associates</strong>: some links to props on Amazon UK are affiliate links. As an Amazon Associate I earn from qualifying purchases. If you click one, Amazon may set cookies to record the referral, under Amazon’s own privacy notice.</li>
<li><strong>Gumroad</strong> sells our optional print-ready PDFs. If you buy one, Gumroad handles the payment and your details under its own privacy policy. We receive the order details Gumroad provides, such as your email address, to deliver your purchase.</li>
</ul>
<p>Some of these providers may process data outside the UK. Where they do, they are responsible for using appropriate safeguards.</p>

<h2>Children</h2>
<p>Our games are designed for families, schools and care homes. Children can play without giving us any personal information.</p>

<h2>How long we keep data</h2>
<p>Game information saved in your browser stays there until you clear it. Emails are kept only as long as needed to deal with your message.</p>

<h2>Your rights</h2>
<p>Under UK data protection law you can ask to see, correct or delete personal data we hold about you, object to how we use it, and withdraw consent at any time. Email <strong>hello@christmasescaperoom.co.uk</strong>. If you’re unhappy with how we handle your data, you can complain to the Information Commissioner’s Office (ICO) at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk</a>.</p>

<h2>Changes</h2>
<p>We’ll update this page if anything changes, and show the new date at the top.</p>
</div>"""
    page("privacy/", "Privacy and Cookies | Christmas Escape Room",
         "How Christmas Escape Room handles privacy and cookies: no sign-up needed to play, and Google ads with consent for UK and EU visitors.",
         body, crumbs=[("Privacy and cookies", "privacy/")])
