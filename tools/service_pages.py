"""Builds the 31 service pages, the services index and the pricing page.

Content comes from services.py, prices from pricing.py. Every price element
carries all six regional values as data attributes; assets/js/main.js shows
the visitor's own region (see `regionPrices` there). Without JavaScript, and
for search engines, the US price is shown and the full regional table is in
the HTML.
"""
import html
import re
import markdown as md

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


def price_attrs(slug):
    """data-p-us="$1,500" ... on any element that shows a regional price."""
    row = TABLE[slug]
    return ' '.join('data-p-%s="%s"' % (c.lower(), esc(pricing.fmt(row[c][0], c))) for c in REGION_CODES)


def price_span(slug, prefix='From '):
    amount, unit = TABLE[slug]['US']
    return '<span class="price-val" data-price %s data-unit="%s">%s%s%s</span>' % (
        price_attrs(slug), unit, prefix, esc(pricing.fmt(amount, 'US')), unit_txt(unit, short=True))


def all_regions_sentence(slug):
    row = TABLE[slug]
    unit = row['US'][1]
    parts = []
    for code, label, *_ in pricing.REGIONS:
        parts.append('%s in %s' % (pricing.fmt(row[code][0], code), 'the ' + label if code in ('US', 'GB', 'AE') else label))
    s = ', '.join(parts[:-1]) + ' and ' + parts[-1]
    return s + (' a month' if unit == 'month' else '')


def cost_answer(s):
    n = s.get('noun') or noun(s)
    d = s['drivers']
    return ('Pricing for %s starts at %s. That covers %s. The price goes up with %s We send a fixed quote within 48 hours of your brief.'
            % (n, all_regions_sentence(s['slug']), s['starts'], d[0].lower() + d[1:]))


def region_table(slug, highlight=True):
    row = TABLE[slug]
    unit = row['US'][1]
    rows = ''.join('<tr data-region-row="%s"><th scope="row">%s</th><td>%s%s</td></tr>' % (
        code, label, esc(pricing.fmt(row[code][0], code)), unit_txt(unit)) for code, label, *_ in pricing.REGIONS)
    return '<table class="price-table"><thead><tr><th scope="col">Region</th><th scope="col">Starting price</th></tr></thead><tbody>%s</tbody></table>' % rows


def region_select():
    opts = ''.join('<option value="%s">%s (%s)</option>' % (c, l, cur) for c, l, cur, *_ in pricing.REGIONS)
    return '<label class="region-pick"><span>Prices for</span><select data-region-select aria-label="Show prices for region">%s</select></label>' % opts


def offers_ld(slug):
    row = TABLE[slug]
    unit = row['US'][1]
    offers = []
    for code, label, cur, *_ in pricing.REGIONS:
        o = {"@type": "Offer", "priceCurrency": cur, "price": str(row[code][0]), "availability": "https://schema.org/InStock",
             "areaServed": label, "url": SITE + '/services/' + slug}
        if unit == 'month':
            o["priceSpecification"] = {"@type": "UnitPriceSpecification", "price": str(row[code][0]), "priceCurrency": cur, "unitCode": "MON", "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "MON"}}
        else:
            o["priceSpecification"] = {"@type": "PriceSpecification", "minPrice": str(row[code][0]), "priceCurrency": cur}
        offers.append(o)
    return offers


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


def plain(a):
    """FAQ answer without Markdown links, for structured data."""
    return MD_LINK.sub(r'\1', a)


def rich(a):
    """FAQ answer as HTML; [text](url) becomes a link."""
    return MD_LINK.sub(r'<a href="\2">\1</a>', esc(a))


def faq_html(items):
    return ''.join('<details class="card" data-reveal><summary style="cursor:pointer;font-family:var(--font-heading);font-weight:700;">%s</summary><p class="mt-2">%s</p></details>' % (esc(q), rich(a)) for q, a in items)


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in items]}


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
    main = f'''    <section class="hero" style="padding-bottom:4rem;">
      <div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/services">Services</a><span>/</span><span>{esc(s['name'])}</span></nav>
        <div data-reveal>
          <span class="eyebrow">{esc(s['cat'])}</span>
          <h1>{esc(s['h1'])}</h1>
          <p class="lede">{esc(s['tagline'])}</p>
          <p class="price-badge mt-3"><span class="pixel">Starting price</span> {price_span(slug)}</p>
          <div class="cluster mt-3"><a href="#get-quote" class="btn btn--primary" data-magnetic>Get a fixed quote <i class="ph-bold ph-arrow-right" aria-hidden="true"></i></a><a href="https://wa.me/917231873730" class="btn btn--ghost" rel="noopener">Chat on WhatsApp</a></div>
          <p class="mt-2" style="font-size:0.9rem;">Fixed quote in 48 hours &middot; Senior team &middot; Code and IP assigned to you &middot; Clients in the USA, UK, Australia, Europe, UAE and India</p>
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
          <p class="mt-2">Prices are set for each market, not converted at the exchange rate. Every project gets a written scope and a fixed quote within 48 hours, so you know the total before we start. See <a href="/pricing">all our prices</a>.</p>
        </div>
        <div data-reveal>
          {region_select()}
          {region_table(slug)}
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
            <li><i class="ph-bold ph-check" aria-hidden="true"></i><span>No obligation, no sales pressure</span></li>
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
          <p class="lede">31 services from one team that answers for all of them, from your first website to the ERP that runs your warehouse. Every service shows its starting price for your region.</p>
          <div class="cluster mt-3">{region_select()}<a href="/pricing" class="btn btn--ghost">Full price list</a></div>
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
    return ('/services', 'Software, App, Website & AI Development Services | QivaLabs',
            'All 31 QivaLabs services with starting prices: websites, mobile apps, custom software, ERP, AI agents, automation, cloud, SEO and support.', main, ld)


# ---------------------------------------------------------------- pricing page
PRICING_FAQ = [
    ('How much does a website cost?', 'A business website from QivaLabs starts at ' + all_regions_sentence('website-design-development') + '. That covers a 5-page, mobile-first site with a contact form, basic SEO and hosting setup. Online stores start at ' + all_regions_sentence('ecommerce-solutions') + '.'),
    ('How much does it cost to build an app?', 'Mobile apps start at ' + all_regions_sentence('mobile-app-development') + ' for a simple app with little or no backend. Apps with accounts, payments and an admin panel cost more; you get a fixed quote within 48 hours of your brief.'),
    ('How much does an AI agent or chatbot cost?', 'AI agents and chatbots start at ' + all_regions_sentence('ai-integrated-automation') + ' for a pilot on one process that answers from your own data. Model usage fees are billed separately at cost.'),
    ('How much does custom software cost?', 'Custom software starts at ' + all_regions_sentence('custom-software-development') + ' for a small internal tool with logins, roles and one core workflow.'),
    ('How much does SEO cost per month?', 'SEO starts at ' + all_regions_sentence('seo-performance-optimization') + ' for technical SEO, on-page fixes and a monthly report for one site.'),
    ('Why are prices different in each country?', 'We set prices for each market rather than converting at the exchange rate, so they reflect what businesses there usually budget. The team, process and quality are the same everywhere.'),
    ('Are these prices final?', 'They are starting prices. After a short brief we send a written scope and a fixed quote within 48 hours, and that quote is what you pay unless you change the scope.'),
]


def pricing_page():
    head = ''.join('<th scope="col" data-region-col="%s">%s<br><small>%s</small></th>' % (c, l, cur) for c, l, cur, *_ in pricing.REGIONS)
    body = ''
    for cat in CATEGORIES:
        body += '<tr class="price-cat"><th colspan="%d" scope="colgroup">%s</th></tr>' % (len(pricing.REGIONS) + 1, esc(cat))
        for s in [x for x in SERVICES if x['cat'] == cat]:
            row = TABLE[s['slug']]
            unit = row['US'][1]
            cells = ''.join('<td data-region-col="%s">%s%s</td>' % (c, esc(pricing.fmt(row[c][0], c)), '<small>/mo</small>' if unit == 'month' else '') for c in REGION_CODES)
            body += '<tr><th scope="row"><a href="/services/%s">%s</a></th>%s</tr>' % (s['slug'], esc(s['name']), cells)
    cards = ''
    for slug in ['website-design-development', 'ecommerce-solutions', 'mobile-app-development', 'ai-integrated-automation', 'custom-software-development', 'seo-performance-optimization']:
        s = BY_SLUG[slug]
        cards += f'''          <a class="card" href="/services/{slug}" data-reveal>
            <span class="card__icon"><i class="ph-bold {s['icon']}" aria-hidden="true"></i></span>
            <h3>{esc(s['name'])}</h3>
            <p class="price-big mt-2">{price_span(slug)}</p>
            <p style="font-size:.9rem;" class="mt-2">{esc(s['starts'][0].upper() + s['starts'][1:])}.</p>
          </a>
'''
    main = f'''    <section class="hero" style="padding-bottom:4rem;">
      <div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span>Pricing</span></nav>
        <div data-reveal>
          <span class="eyebrow">Pricing</span>
          <h1>What a website, app or software project costs with QivaLabs</h1>
          <p class="lede">Starting prices for all 31 services, set for your market. Every project gets a written scope and a fixed quote within 48 hours, so you know the total before we start.</p>
          <div class="cluster mt-3">{region_select()}<a href="#get-quote" class="btn btn--primary">Get a fixed quote</a></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal><h2>Most asked-about prices</h2><p>The prices below switch to your region automatically. Change it with the menu above.</p></div>
        <div class="grid grid--3" data-reveal-group>
{cards}        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head" data-reveal><h2>Full price list by region</h2><p>Starting prices. Monthly services are marked /mo; everything else is a one-time project price. Prices exclude local taxes and third-party fees such as hosting, app store accounts, ad spend and AI model usage.</p></div>
        <div class="table-scroll" data-reveal><table class="price-table price-table--wide"><thead><tr><th scope="col">Service</th>{head}</tr></thead><tbody>{body}</tbody></table></div>
      </div>
    </section>

    <section class="section">
      <div class="container" style="max-width:56rem;">
        <div class="section-head" data-reveal><span class="eyebrow">FAQ</span><h2 class="mt-3">Questions about cost</h2></div>
        <div class="stack">{faq_html(PRICING_FAQ)}</div>
      </div>
    </section>

{lead_form_section('get-quote', 'Get a fixed quote for your project', 'Send a short brief. You get a written scope, a timeline and a fixed price within 48 hours.')}'''
    catalog = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "QivaLabs services and starting prices", "url": SITE + "/pricing",
               "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": SITE + '/services/' + s['slug']},
                                    "priceCurrency": "USD", "price": str(TABLE[s['slug']]['US'][0])} for s in SERVICES]}
    ld = [breadcrumbs([('Home', '/'), ('Pricing', '/pricing')]), catalog, faq_ld(PRICING_FAQ)]
    return ('/pricing', 'Website, App & Software Development Cost (2026 Prices) | QivaLabs',
            'How much a website, mobile app, AI agent, custom software or SEO costs with QivaLabs in 2026, with starting prices for the USA, UK, Europe, Australia, UAE and India.',
            main, ld)
