"""Builds the 31 service pages, the services index and the pricing page.

Content comes from services.py, prices from pricing.py. Every price element
names its service in data-price; assets/js/main.js looks up the value and shows
the visitor's own region (see `applyRegion` there). Without JavaScript, and
for search engines, the US price is shown. Each country also has its own page,
/pricing/<country>, built with that country's prices in the HTML.

In FAQ answers, {{price:slug}} becomes a regional price.
"""
import html
import re
import markdown as md

import geo
import pricing
from services import SERVICES, SPECIALIST, BY_SLUG, CATEGORIES, SHARED_FAQ

SITE = 'https://www.qivalabs.com'
REGION_CODES = [r[0] for r in pricing.REGIONS]
TABLE = pricing.table()
for _s in SPECIALIST:  # specialist pages share the price of the service they belong to
    TABLE[_s['slug']] = TABLE[_s['price_as']]


def esc(s):
    return html.escape(s, quote=True)


KEEP = {'AI', 'UI/UX', 'CRM', 'ERP', 'SaaS', 'API', 'QA', 'AMC', 'SEO', 'BI', 'WhatsApp', 'IT', 'DevOps', 'iOS', 'Android', 'Shopify', '24/7'}


def noun(s):
    """'Website Design and Development' -> 'website design and development', keeping acronyms."""
    return ' '.join(w if w in KEEP else w.lower() for w in s['name'].split())


def unit_txt(unit, short=False):
    if unit != 'month':
        return ''
    return '/mo' if short else ' a month'


def price_data():
    """{slug: {region: "$1,500"}} for assets/js/geo-data.js. Kept out of the HTML so each page states one price."""
    return {slug: {c: pricing.fmt(row[c][0], c) for c in REGION_CODES} for slug, row in TABLE.items()}


def price_span(slug, prefix='From ', code='US'):
    amount, unit = TABLE[slug][code]
    return '<span class="price-val" data-price="%s" data-unit="%s">%s%s%s</span>' % (
        slug, unit, prefix, esc(pricing.fmt(amount, code)), unit_txt(unit, short=True))


def cost_answer(s):
    n = s.get('noun') or noun(s)
    d = s['drivers']
    return ('Pricing for %s starts at %s. That covers %s. The price goes up with %s We send a fixed quote within 48 hours of your brief.'
            % (n, '{{price:%s}}' % s['slug'], s['starts'], d[0].lower() + d[1:]))


def region_select():
    opts = ''.join('<option value="%s">%s (%s)</option>' % (c, l, cur) for c, l, cur, *_ in pricing.REGIONS)
    return '<label class="region-pick"><span>Prices for</span><select data-region-select aria-label="Show prices for region">%s</select></label>' % opts


def offers_ld(slug, code='US'):
    """The price shown in the HTML of this page, so schema and page always agree."""
    amount, unit = TABLE[slug][code]
    label, cur = next((r[1], r[2]) for r in pricing.REGIONS if r[0] == code)
    o = {"@type": "Offer", "priceCurrency": cur, "price": str(amount), "availability": "https://schema.org/InStock",
         "areaServed": label, "url": SITE + '/services/' + slug}
    if unit == 'month':
        o["priceSpecification"] = {"@type": "UnitPriceSpecification", "price": str(amount), "priceCurrency": cur, "unitCode": "MON", "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "MON"}}
    else:
        o["priceSpecification"] = {"@type": "PriceSpecification", "minPrice": str(amount), "priceCurrency": cur}
    return [o]


def related_cards(s):
    out = ''
    for r in s['related']:
        x = BY_SLUG[r]
        out += f'''          <a href="/services/{r}" class="card" data-reveal>
            <span class="card__icon"><i class="ph-bold {x['icon']}" aria-hidden="true"></i></span>
            <h3 style="font-size:1.05rem;">{esc(x['name'])}</h3>
            <p style="font-size:0.85rem;margin-top:0.4rem;">{esc(x['card'])}</p>
            <p class="price-line mt-2">{price_span(r)}</p>
          </a>
'''
    return out


MD_LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')


PRICE_TOKEN = re.compile(r'\{\{price:([a-z0-9-]+)\}\}')


def plain(a, code='US'):
    """FAQ answer without Markdown links, for structured data."""
    a = PRICE_TOKEN.sub(lambda m: pricing.fmt(TABLE[m.group(1)][code][0], code) + unit_txt(TABLE[m.group(1)][code][1], short=True), a)
    return MD_LINK.sub(r'\1', a)


def rich(a, code='US'):
    """FAQ answer as HTML; [text](url) becomes a link."""
    a = MD_LINK.sub(r'<a href="\2">\1</a>', esc(a))
    return PRICE_TOKEN.sub(lambda m: price_span(m.group(1), prefix='', code=code), a)


def faq_html(items, code='US'):
    return ''.join('<details class="card" data-reveal><summary style="cursor:pointer;font-family:var(--font-heading);font-weight:700;">%s</summary><p class="mt-2">%s</p></details>' % (esc(q), rich(a, code)) for q, a in items)


def faq_ld(items, code='US'):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a, code)}} for q, a in items]}


def breadcrumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def service_faq(s):
    return [('How much does %s cost?' % (s.get('noun') or noun(s)), cost_answer(s))] + s.get('faq', []) + SHARED_FAQ


def service_page(s):
    """Returns (url, title, desc, main_html, ld_list)."""
    slug = s['slug']
    url = '/services/' + slug
    amount, unit = TABLE[slug]['US']
    body = md.markdown(s['body'].strip(), extensions=['extra'])
    body = body.replace('<p>', '<p class="mt-2">')
    inc = ''.join('<li><i class="ph-bold ph-check" aria-hidden="true"></i><span>%s</span></li>' % esc(i) for i in s['includes'])
    faqs = service_faq(s)
    gk = geo.CAT_KEY[s['cat']]
    main = f'''    <section class="hero" style="padding-bottom:4rem;">
      <div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/services">Services</a><span>/</span><span>{esc(s['name'])}</span></nav>
        <div data-reveal>
          <span class="eyebrow">{esc(s['cat'])}</span>
          <h1>{esc(s['h1'])}</h1>
          <p class="lede">{esc(s['tagline'])}</p>
          <p class="price-badge mt-3"><span class="pixel">Starting price</span> {price_span(slug)}</p>
          <div class="cluster mt-3"><a href="#get-quote" class="btn btn--primary" data-magnetic>Get a fixed quote <i class="ph-bold ph-arrow-right" aria-hidden="true"></i></a><a href="https://wa.me/917231873730" class="btn btn--ghost" rel="noopener">Chat on WhatsApp</a></div>
          <p class="mt-2" style="font-size:0.9rem;">Fixed quote in 48 hours. You own the code. <span data-geo-text="line">{geo.DEFAULT['line']}</span></p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container service-layout">
        <div class="prose-service" data-reveal>
{body}
        </div>
        <aside data-reveal>
          <div class="card service-aside">
            <h2 class="h-sm">What's included</h2>
            <ul class="includes-list mt-3">{inc}</ul>
            <hr class="divider">
            <p class="pixel" style="font-size:.7rem;">Starting price</p>
            <p class="price-big">{price_span(slug, prefix='')}</p>
            <p style="font-size:.9rem;" class="mt-1">for {esc(s['starts'])}.</p>
            <a href="#get-quote" class="btn btn--primary btn--block mt-3">Get a fixed quote</a>
          </div>
        </aside>
      </div>
    </section>

    <section class="section section--alt" id="cost">
      <div class="container cost-layout">
        <div data-reveal>
          <span class="eyebrow">Pricing</span>
          <h2 class="mt-3">How much does {esc(s.get('noun') or noun(s))} cost?</h2>
          <p class="mt-3">Pricing for {esc(s.get('noun') or noun(s))} starts at {price_span(slug, prefix='')}, for {esc(s['starts'])}.</p>
          <p class="mt-2"><strong>What pushes the price up:</strong> {esc(s['drivers'])}</p>
          <p class="mt-2">You get a written scope and a fixed quote within 48 hours, so you know the total before we start. <a href="/pricing" data-geo-link="pricing">See all our prices</a></p>
        </div>
        <div data-reveal>
          <div class="card">
            <h3 data-geo-text="{gk}-h">{geo.DEFAULT[gk + '-h']}</h3>
            <p class="mt-2" data-geo-text="{gk}">{geo.DEFAULT[gk]}</p>
            <p class="mt-3"><a href="/#regions" data-geo-link="market">See how we work in your country</a></p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal><h2>Often paired with {esc(s['name'])}</h2></div>
        <div class="related-grid" data-reveal-group>
{related_cards(s)}        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container" style="max-width:56rem;">
        <div class="section-head" data-reveal><span class="eyebrow">FAQ</span><h2 class="mt-3">{esc(s['name'])}: common questions</h2></div>
        <div class="stack">{faq_html(faqs)}</div>
      </div>
    </section>

{lead_form_section('get-quote', 'Get a fixed quote for ' + (s.get('noun') or noun(s)), 'Tell us what you need. You get a written scope, a timeline and a fixed price within 48 hours.', preselect=s.get('price_as', slug))}'''
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": s['h1'], "serviceType": s['name'], "description": s['desc'],
                  "url": SITE + url, "provider": {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": "QivaLabs LLP", "url": SITE + "/"}, "category": s['cat'],
                  "areaServed": [r[1] for r in pricing.REGIONS], "keywords": ', '.join(s['keywords']),
                  "offers": offers_ld(slug)}
    ld = [service_ld, breadcrumbs([('Home', '/'), ('Services', '/services'), (s['name'], url)]), faq_ld(faqs)]
    desc = s['desc']
    return url, s['title'], desc, main, ld


# ---------------------------------------------------------------- lead form (home, services, pricing)
def service_options(preselect=None):
    opts = '<option value="">Choose a service</option>'
    for cat in CATEGORIES:
        opts += '<optgroup label="%s">' % esc(cat)
        for s in [x for x in SERVICES if x['cat'] == cat]:
            sel = ' selected' if s['slug'] == preselect else ''
            opts += '<option value="%s"%s>%s</option>' % (s['slug'], sel, esc(s['name']))
        opts += '</optgroup>'
    return opts


def lead_form_section(anchor, heading, intro, preselect=None, eyebrow='Get in touch'):
    p = (anchor or 'lead') + '-'
    return f'''    <section class="section section--deep" id="{anchor}">
      <div class="container split lead-split">
        <div data-reveal>
          <span class="eyebrow">{esc(eyebrow)}</span>
          <h2 class="mt-3">{esc(heading)}</h2>
          <p class="lede mt-2">{esc(intro)}</p>
          <ul class="includes-list mt-3">
            <li><i class="ph-bold ph-check" aria-hidden="true"></i><span>Written scope, timeline and fixed price in 48 hours</span></li>
            <li><i class="ph-bold ph-check" aria-hidden="true"></i><span>NDA signed before the first detailed call</span></li>
            <li><i class="ph-bold ph-check" aria-hidden="true"></i><span>Calls in your working hours, quotes in your currency</span></li>
            <li><i class="ph-bold ph-check" aria-hidden="true"></i><span>No obligation to go ahead</span></li>
          </ul>
          <p class="mt-3" style="font-size:.95rem;">Prefer to talk? <a href="https://wa.me/917231873730" rel="noopener">WhatsApp +91 72318 73730</a> or email <a href="mailto:sales@qivalabs.com">sales@qivalabs.com</a>.</p>
        </div>
        <div class="card lead-card" data-reveal>
          <div class="form-status" data-form-status hidden></div>
          <form data-lead-form="/admin/api/public/contact">
            <div class="grid grid--2" style="gap:0 1.25rem;">
              <div class="field"><label for="{p}name">Your name *</label><input id="{p}name" name="name" type="text" required autocomplete="name" placeholder="Your name"></div>
              <div class="field"><label for="{p}email">Email *</label><input id="{p}email" name="email" type="email" required autocomplete="email" placeholder="you@company.com"></div>
              <div class="field"><label for="{p}phone">Phone or WhatsApp</label><input id="{p}phone" name="phone" type="tel" autocomplete="tel" placeholder="+1 555 123 4567"></div>
              <div class="field"><label for="{p}service">What do you need?</label><select id="{p}service" name="service">{service_options(preselect)}</select></div>
            </div>
            <div class="field"><label for="{p}message">Tell us about the work *</label><textarea id="{p}message" name="message" required rows="4" placeholder="What are you building, who is it for, and when do you need it?"></textarea></div>
            <input type="hidden" name="country" data-region-field>
            <button type="submit" class="btn btn--primary btn--block">Get my fixed quote <i class="ph-bold ph-arrow-right" aria-hidden="true"></i></button>
            <p class="form-note">We reply within 48 hours. By sending this form you agree to our <a href="/privacy-policy">privacy policy</a>.</p>
          </form>
        </div>
      </div>
    </section>
'''


# ---------------------------------------------------------------- services index
def services_index():
    filt = '<button class="filter-btn is-active" data-filter="all" aria-pressed="true">All services</button>' + ''.join(
        '<button class="filter-btn" data-filter="%s" aria-pressed="false">%s</button>' % (esc(c), esc(c)) for c in CATEGORIES)
    cards = ''
    for cat in CATEGORIES:
        for s in [x for x in SERVICES if x['cat'] == cat]:
            cards += f'''          <a href="/services/{s['slug']}" class="card service-item" data-category="{esc(cat)}">
            <span class="card__icon"><i class="ph-bold {s['icon']}" aria-hidden="true"></i></span>
            <h3>{esc(s['name'])}</h3>
            <p style="font-size:0.9rem;margin-top:0.5rem;">{esc(s['card'])}</p>
            <p class="price-line mt-3">{price_span(s['slug'])}</p>
            <span class="tag tag--neutral mt-2" style="display:inline-block;">{esc(cat)}</span>
          </a>
'''
    main = f'''    <section class="hero" style="padding-bottom:4rem;">
      <div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span>Services</span></nav>
        <div data-reveal>
          <span class="eyebrow">What we do</span>
          <h1>Software, app, website and AI development services</h1>
          <p class="lede">We offer 31 services, from a first website to the ERP that runs your warehouse. Each one shows its starting price for your country. <span data-geo-text="line">{geo.DEFAULT['line']}</span></p>
          <div class="cluster mt-3">{region_select()}<a href="/pricing" class="btn btn--ghost" data-geo-link="pricing">Full price list</a></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="filter-bar" id="services-filter-bar" data-filter-bar=".service-item">{filt}</div>
        <div class="grid grid--3" id="services-grid">
{cards}        </div>
      </div>
    </section>

{lead_form_section('get-quote', 'Not sure which service you need?', "Tell us what's slowing your business down and we'll suggest where to start, with a fixed quote in 48 hours.")}'''
    ld = [breadcrumbs([('Home', '/'), ('Services', '/services')]),
          {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + '/services/' + s['slug'], "name": s['name']} for i, s in enumerate(SERVICES)]}]
    return ('/services', 'Software Development Services: Web, App, AI | QivaLabs',
            '31 software development services with starting prices: websites, mobile apps, custom software, ERP, AI agents, automation, cloud, SEO and support.', main, ld)


# ---------------------------------------------------------------- pricing pages
TOP_PRICES = ['website-design-development', 'ecommerce-solutions', 'mobile-app-development', 'ai-integrated-automation', 'custom-software-development', 'seo-performance-optimization']


def pricing_faq(code=None):
    """code=None is the general page, which shows the visitor's own country."""
    p = geo.PRICING.get(code)
    where = ' in ' + p['place'] if p else ''
    items = [
        ('How much does a website cost%s?' % where, 'A business website from QivaLabs starts at {{price:website-design-development}}. That covers five pages, a mobile-first design, a contact form, basic SEO and hosting setup. More pages, custom design, copywriting and bookings add to it.'),
        ('How much does an online store cost%s?' % where, 'An online store starts at {{price:ecommerce-solutions}} for Shopify on a premium theme, set up with your products, payments, shipping and taxes. Shopify\'s own plan and card fees are separate.'),
        ('How much does it cost to build an app%s?' % where, 'A simple app with little or no backend starts at {{price:mobile-app-development}} on iOS and Android. Accounts, payments and an admin panel are the usual reasons an app costs more.'),
        ('How much does an AI agent or chatbot cost%s?' % where, 'AI agents and chatbots start at {{price:ai-integrated-automation}} for a pilot on one process, using your own data. The model provider\'s usage fees are billed at cost.'),
        ('How much does custom software cost%s?' % where, 'Custom software starts at {{price:custom-software-development}} for a small tool with logins, user roles and one main workflow.'),
        ('How much does SEO cost per month%s?' % where, 'SEO starts at {{price:seo-performance-optimization}} for technical fixes, on-page work, Google Business Profile upkeep and a monthly report for one site.'),
    ]
    if p:
        items += [('Do these prices include %s?' % p['tax'], 'No. If %s applies to your purchase, it is separate, and so are third-party fees such as hosting, app store accounts, ad spend and AI usage. Your accountant can confirm how %s works when you buy from a company in India.' % (p['tax'], p['tax']) if code != 'IN' else 'No. Any GST that applies is separate, and so are third-party fees such as hosting, app store accounts, ad spend, WhatsApp messages and AI usage.')]
    else:
        items += [('Why are prices different in each country?', 'We set prices for each market, based on what businesses there usually budget for this work. The team and the process are the same everywhere.')]
    items += [('Is the starting price what I will pay?', 'It is what the smallest version costs. After your brief we send a written scope and a fixed quote within 48 hours, and that is the price unless you change the scope.')]
    return items


def price_list(code):
    rows = ''
    for cat in CATEGORIES:
        rows += '<tr class="price-cat"><th colspan="3" scope="colgroup">%s</th></tr>' % esc(cat)
        for s in [x for x in SERVICES if x['cat'] == cat]:
            rows += '<tr><th scope="row"><a href="/services/%s">%s</a></th><td class="price-what">%s</td><td>%s</td></tr>' % (
                s['slug'], esc(s['name']), esc(s['starts'][0].upper() + s['starts'][1:]), price_span(s['slug'], prefix='', code=code))
    return '<div class="table-scroll" data-reveal><table class="price-table price-table--list"><thead><tr><th scope="col">Service</th><th scope="col">What the starting price covers</th><th scope="col">From</th></tr></thead><tbody>%s</tbody></table></div>' % rows


def pricing_page(code=None):
    """General /pricing (code=None) or one country's page. Returns (url, title, desc, main, ld)."""
    p = geo.PRICING.get(code)
    c = code or 'US'
    url = '/pricing/' + p['slug'] if p else '/pricing'
    faqs = pricing_faq(code)
    cards = ''
    for slug in TOP_PRICES:
        s = BY_SLUG[slug]
        cards += f'''          <a class="card" href="/services/{slug}" data-reveal>
            <span class="card__icon"><i class="ph-bold {s['icon']}" aria-hidden="true"></i></span>
            <h3>{esc(s['name'])}</h3>
            <p class="price-big mt-2">{price_span(slug, code=c)}</p>
            <p style="font-size:.9rem;" class="mt-2">{esc(s['starts'][0].upper() + s['starts'][1:])}.</p>
          </a>
'''
    others = ''.join('<a class="card product" href="/pricing/%s" data-region-card="%s" data-reveal><h3>%s</h3><p class="mt-2">%s</p></a>' % (
        x['slug'], k, esc(next(r[1] for r in pricing.REGIONS if r[0] == k)), esc(geo.REGIONS[k]['price-note'].split('. ')[0] + '.')) for k, x in geo.PRICING.items() if k != code)
    g = geo.REGIONS[code] if p else geo.DEFAULT
    h1 = '<h1>%s</h1>' % esc(g['price-h']) if p else '<h1 data-geo-text="price-h">%s</h1>' % esc(g['price-h'])
    note = esc(g['price-note']) if p else '<span data-geo-text="price-note">%s</span>' % esc(g['price-note'])
    crumbs = [('Home', '/'), ('Pricing', '/pricing')] + ([(next(r[1] for r in pricing.REGIONS if r[0] == code), url)] if p else [])
    bc = '<a href="/">Home</a><span>/</span>' + ('<a href="/pricing">Pricing</a><span>/</span><span>%s</span>' % esc(crumbs[-1][0]) if p else '<span>Pricing</span>')
    local = f'''    <section class="section">
      <div class="container cost-layout">
        <div data-reveal><h2>How do you pay?</h2><p class="mt-3">{esc(p['why'])}</p><p class="mt-2">{esc(g['line'])} <a href="{g['market']}">{esc(g['marketLabel'])}</a></p></div>
        <div data-reveal><h2>How do our prices compare?</h2><p class="mt-3">{rich(p['rate'])}</p></div>
      </div>
    </section>

''' if p else ''
    main = f'''    <section class="hero" style="padding-bottom:4rem;"{' data-region-fixed="%s"' % code if p else ''}>
      <div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb">{bc}</nav>
        <div data-reveal>
          <span class="eyebrow">Pricing</span>
          {h1}
          <p class="lede">Websites start at {price_span('website-design-development', prefix='', code=c)}, online stores at {price_span('ecommerce-solutions', prefix='', code=c)}, mobile apps at {price_span('mobile-app-development', prefix='', code=c)} and AI agents at {price_span('ai-integrated-automation', prefix='', code=c)}. Send a short brief and you get a written scope and a fixed quote within 48 hours.</p>
          <div class="cluster mt-3">{'' if p else region_select()}<a href="#get-quote" class="btn btn--primary">Get a fixed quote</a></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal><h2>What do people ask us to price most?</h2><p>{note}</p></div>
        <div class="grid grid--3" data-reveal-group>
{cards}        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head" data-reveal><h2>What does each service cost?</h2><p>These are starting prices for all 31 services. Services marked /mo are monthly, and the rest are one-time projects.</p></div>
        {price_list(c)}
      </div>
    </section>

{local}    <section class="section{' section--alt' if p else ''}">
      <div class="container" style="max-width:56rem;">
        <div class="section-head" data-reveal><span class="eyebrow">FAQ</span><h2 class="mt-3">Questions about cost</h2></div>
        <div class="stack">{faq_html(faqs, c)}</div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal><h2>{'Prices in other countries' if p else 'Prices by country'}</h2></div>
        <div class="grid grid--3" data-reveal-group>{others}</div>
      </div>
    </section>

{lead_form_section('get-quote', 'Get a fixed quote for your project', 'Send a short brief. You get a written scope, a timeline and a fixed price within 48 hours.')}'''
    cur = next(r[2] for r in pricing.REGIONS if r[0] == c)
    catalog = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "QivaLabs services and starting prices" + (' in ' + p['place'] if p else ''), "url": SITE + url,
               "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": SITE + '/services/' + s['slug'], "provider": {"@id": SITE + "/#org"}},
                                    "priceCurrency": cur, "price": str(TABLE[s['slug']][c][0])} for s in SERVICES]}
    ld = [breadcrumbs(crumbs), catalog, faq_ld(faqs, c)]
    if p:
        return url, p['title'], p['desc'], main, ld
    return (url, 'Website, App and Software Development Cost 2026 | QivaLabs',
            'What a website, mobile app, Shopify store, AI agent or custom software costs in 2026, with starting prices for your country and a fixed quote in 48 hours.', main, ld)
