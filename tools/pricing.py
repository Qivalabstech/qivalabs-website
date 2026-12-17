"""Starting prices for every service, per region.

Prices are set per market, not converted at the exchange rate: India is priced
for Indian budgets, and the US, UK, Europe, Australia and the UAE are priced
just under what a local small agency would charge.

Edit USD and INR here. The other currencies are worked out from USD with
MARKET (a market factor, not an FX rate) and rounded to tidy numbers, unless
a service gives its own value in OVERRIDES.
"""

REGIONS = [
    # code, label, currency, symbol, market factor against USD
    ('US', 'United States', 'USD', '$', 1.0),
    ('GB', 'United Kingdom', 'GBP', '£', 0.8),
    ('EU', 'Europe', 'EUR', '€', 0.92),
    ('AU', 'Australia', 'AUD', 'A$', 1.5),
    ('AE', 'UAE', 'AED', 'AED ', 3.67),
    ('IN', 'India', 'INR', '₹', None),
]

# slug: (USD, INR, unit)   unit: 'once' or 'month'
PRICES = {
    'website-design-development':        (1500, 25000, 'once'),
    'ecommerce-solutions':               (2500, 75000, 'once'),
    'mobile-app-development':            (6000, 150000, 'once'),
    'ai-integrated-automation':          (2000, 50000, 'once'),
    'business-automation':               (900, 30000, 'once'),
    'business-process-automation':       (3000, 125000, 'once'),
    'custom-software-development':       (5000, 250000, 'once'),
    'crm-erp-solutions':                 (2500, 100000, 'once'),
    'saas-product-development':          (12000, 1000000, 'once'),
    'enterprise-web-applications':       (15000, 1000000, 'once'),
    'loan-origination-software':         (12000, 600000, 'once'),
    'api-development-integration':       (1200, 50000, 'once'),
    'third-party-system-integration':    (800, 30000, 'once'),
    'payment-gateway-integration':       (500, 15000, 'once'),
    'ui-ux-design':                      (1200, 40000, 'once'),
    'branding-identity':                 (800, 25000, 'once'),
    'seo-performance-optimization':      (400, 15000, 'month'),
    'digital-marketing':                 (600, 25000, 'month'),
    'cloud-solutions-migration':         (1500, 60000, 'once'),
    'devops-infrastructure':             (1500, 60000, 'once'),
    'cybersecurity-solutions':           (1200, 45000, 'once'),
    'data-analytics-bi':                 (1800, 75000, 'once'),
    'database-design-management':        (900, 35000, 'once'),
    'hosting-domain-management':         (49, 1500, 'month'),
    'maintenance-amc':                   (99, 4000, 'month'),
    '24-7-technical-support':            (299, 15000, 'month'),
    'dedicated-account-management':      (400, 20000, 'month'),
    'quality-assurance-testing':         (800, 30000, 'once'),
    'technical-documentation-training':  (600, 20000, 'once'),
    'it-consulting':                     (500, 20000, 'once'),
    'customer-support-services':         (800, 30000, 'once'),
}

# (slug, region code): value, where a rounded market factor would look wrong
OVERRIDES = {
    ('mobile-app-development', 'AE'): 29000,   # matches the Dubai app guide
}


def tidy(x):
    """Round to the kind of number a price list shows."""
    if x < 100:
        return max(9, int(round(x / 5.0) * 5) - 1)
    if x < 300:
        return int(round(x / 10.0) * 10) - 1
    if x < 1000:
        return int(round(x / 50.0) * 50)
    if x < 10000:
        return int(round(x / 50.0) * 50)
    return int(round(x / 500.0) * 500)


def table():
    """{slug: {region: (amount, unit)}}"""
    out = {}
    for slug, (usd, inr, unit) in PRICES.items():
        row = {}
        for code, _label, _cur, _sym, f in REGIONS:
            if (slug, code) in OVERRIDES:
                v = OVERRIDES[(slug, code)]
            elif code == 'US':
                v = usd
            elif code == 'IN':
                v = inr
            else:
                v = tidy(usd * f)
            row[code] = (v, unit)
        out[slug] = row
    return out


def fmt(amount, code):
    """Display string for an amount in a region, e.g. '$1,500', '₹1,50,000'."""
    sym = next(r[3] for r in REGIONS if r[0] == code)
    if code == 'IN':
        s = str(int(amount))
        if len(s) > 3:
            head, tail = s[:-3], s[-3:]
            parts = []
            while len(head) > 2:
                parts.insert(0, head[-2:]); head = head[:-2]
            if head: parts.insert(0, head)
            s = ','.join(parts) + ',' + tail
        return sym + s
    return sym + '{:,}'.format(int(amount))


def label(slug, code='US'):
    amount, unit = table()[slug][code]
    return 'From ' + fmt(amount, code) + (' a month' if unit == 'month' else '')
