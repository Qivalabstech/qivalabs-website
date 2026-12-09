"""Product pages: QivaPOS (online, devices, printer), Qiva ERP, Qiva HR. Imported by site.py."""
import html
esc = lambda s: html.escape(s, quote=True)
POS_PHONE = '98758 86678'
POS_PHONE2 = '63671 67738'
EMAIL = 'sales@qivalabs.com'

def ic(i): return f'<i class="ph-bold {i}" aria-hidden="true"></i>'
def cards(items, cols=3):
    return f'<div class="grid grid--{cols}" data-reveal-group>' + ''.join(
        f'<div class="card" data-reveal><span class="card__icon">{ic(i)}</span><h3 class="mt-3">{esc(t)}</h3><p class="mt-2">{esc(b)}</p></div>' for i, t, b in items) + '</div>'
def head(eyebrow, h1, lede, crumbs, ctas, tags):
    bc = ' / '.join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs[:-1]) + (' / ' if len(crumbs) > 1 else '') + f'<span>{esc(crumbs[-1][1])}</span>'
    btn = ''.join(f'<a href="{u}" class="btn {c}">{esc(t)}</a>' for u, t, c in ctas)
    tg = ''.join(f'<span class="tag {c}">{esc(t)}</span>' for t, c in tags)
    return f'''    <section class="hero"><div class="container hero__content">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / {bc}</nav>
        <span class="eyebrow" data-reveal>{esc(eyebrow)}</span>
        <h1 data-text-reveal>{esc(h1)}</h1>
        <p class="lede" data-reveal>{esc(lede)}</p>
        <div class="cluster mt-4" data-reveal>{btn}</div>
        <div class="float-badges" data-reveal>{tg}</div>
    </div></section>'''
def sec(eyebrow, h2, body, alt=False, sub=''):
    return f'''    <section class="section{' section--alt' if alt else ''}"><div class="container">
        <div class="section-head" data-reveal><span class="eyebrow">{esc(eyebrow)}</span><h2 class="mt-3">{esc(h2)}</h2>{('<p>'+esc(sub)+'</p>') if sub else ''}</div>
        {body}
    </div></section>'''
def faq(items):
    return '<div class="stack">' + ''.join(f'<details class="card" data-reveal><summary style="cursor:pointer;font-family:var(--font-heading);font-weight:700;">{esc(q)}</summary><p class="mt-2">{esc(a)}</p></details>' for q, a in items) + '</div>'
def cta(h, p, url='/contact', label='Talk to us'):
    return f'''    <section class="section section--amber"><div class="container text-center">
        <p class="pixel" style="font-size:.8rem;">INSERT COIN TO CONTINUE</p><h2 class="mt-2">{esc(h)}</h2><p class="lede mt-2">{esc(p)}</p>
        <div class="cluster mt-4" style="justify-content:center;"><a href="{url}" class="btn btn--primary">{esc(label)}</a><a href="mailto:{EMAIL}" class="btn btn--ghost">Email {EMAIL}</a></div>
    </div></section>'''
def table(rows, cols=2):
    return '<div class="card" data-reveal style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;">' + ''.join(
        f'<tr><th scope="row" style="text-align:left;padding:.7rem 1rem .7rem 0;border-bottom:1px dashed var(--line);color:var(--text-soft);font-weight:600;white-space:nowrap;">{esc(a)}</th><td style="padding:.7rem 0;border-bottom:1px dashed var(--line);">{esc(b)}</td></tr>' for a, b in rows) + '</table></div>'
def img(src, alt, w, h):
    return f'<div style="background:#fff;border-radius:18px;padding:1.2rem;border:2px solid var(--line);"><img src="/assets/img/qivapos/{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" style="width:100%;height:auto;display:block;"></div>'
def sub_nav(active):
    items = [('/qivapos', 'Overview'), ('/qivapos/online', 'QivaPOS Online'), ('/qivapos/devices', 'QivaPOS Devices'), ('/qivapos/devices#printer', 'Printing')]
    return '<div class="cluster" style="margin:0 0 1rem;">' + ''.join(f'<a class="tag {"tag--lime" if u == active else ""}" href="{u}">{t}</a>' for u, t in items) + '</div>'

POS_FEATURES = [
 ('ph-receipt', 'GST billing and UPI', 'Half and full portions, discounts, automatic CGST/SGST and an exact-amount UPI QR on every bill, paid straight to your bank with no gateway fee.'),
 ('ph-chef-hat', 'Kitchen display', 'Tickets route to Tandoor, Kitchen and Bar screens. Timers turn amber at 8 minutes and red at 15, before a guest complains.'),
 ('ph-table', 'Tables and reservations', 'Floor-wise table map with live status, reservations, and a waitlist with SMS or WhatsApp alerts.'),
 ('ph-qr-code', 'QR table ordering', 'Guests order from their own phone with no app, call the waiter or ask for the bill.'),
 ('ph-device-mobile', 'Captain app and kiosk', 'Captains take orders from any phone browser. Self-order kiosk mode is included.'),
 ('ph-package', 'Inventory and costing', 'Stock is deducted per bill by recipe, with low-stock alerts, purchase orders and food cost per plate.'),
 ('ph-chart-line-up', 'Reports and GST', '18 reports to Excel, CSV or PDF, a daily email to the owner and a GST summary ready for GSTR-1.'),
 ('ph-users-three', 'Staff and payroll', 'PIN clock-in, pay from hours worked, tip split, role permissions and an audit log.'),
 ('ph-heart', 'CRM, loyalty and accounting', 'Customer list, loyalty and gift cards, P&L, nightly cash close and budgets.'),
 ('ph-gauge', 'Owner dashboard', 'Live sales, bills, average bill, best sellers and alerts, on the counter or on a phone.')]

def pos_hub():
    why = cards([('ph-wifi-slash', 'Works without internet', 'Billing, KOTs, QR ordering and printing all run on the restaurant\'s own network, so service carries on when the internet drops.'),
        ('ph-hand-tap', 'Bill in three taps', 'Pick the table, tap Bill, and the guest scans a UPI QR for the exact amount.'),
        ('ph-stack', 'Every module included', 'Inventory, reservations, CRM, loyalty, payroll and accounting come with the licence. No add-on plan to buy later.')])
    paths = '<div class="grid grid--3" data-reveal-group>' + ''.join(
        f'<a class="card product" href="{u}" data-reveal><span class="card__icon">{ic(i)}</span><h3 class="mt-3">{esc(t)}</h3><p class="mt-2">{esc(b)}</p><span class="tag tag--lime mt-2">{esc(l)}</span></a>' for u, i, t, b, l in [
        ('/qivapos/online', 'ph-cloud-check', 'QivaPOS Online', 'The software: billing, kitchen display, QR ordering, inventory, CRM and payroll. One licence per outlet.', 'Rs 35,000 once'),
        ('/qivapos/devices', 'ph-monitor', 'QivaPOS Devices', 'A 15.6 inch counter terminal and a 10.1 inch compact terminal, supplied and set up by QivaLabs.', 'From Rs 26,600'),
        ('/qivapos/devices#printer', 'ph-printer', 'Printing', '80 mm thermal printer for bills and KOTs, with cash drawer support.', 'Rs 5,999')]) + '</div>'
    return head('QivaPOS by QivaLabs', 'Restaurant POS that keeps working when the internet drops.',
        'Billing, kitchen screens, QR ordering, stock and staff in one system, with QivaLabs supplying both the devices and the software. You buy the software once and your data stays with you.',
        [('/qivapos', 'QivaPOS')], [('/qivapos/online', 'Explore QivaPOS Online', 'btn--primary'), ('/qivapos/devices', 'See the devices', 'btn--ghost')],
        [('Rs 35,000 one-time licence', 'tag--lime'), ('Free support in Year 1', ''), ('Works offline', 'tag--pink')]) + \
        sec('Why QivaPOS', 'Run the whole restaurant from one system.', why, sub='QivaPOS runs on a terminal inside your restaurant. Counters, captain phones and kitchen screens connect over your own Wi-Fi.') + \
        sec('Pick a path', 'Software, devices and printing.', paths, alt=True) + \
        sec('Pricing', 'Simple, one-time pricing.', table([('Software licence', 'Rs 35,000 one-time, per outlet, lifetime licence'), ('Support', 'Free in Year 1'), ('AMC from Year 2', '15% of the software price: Rs 5,250 a year'), ('Devices', 'From Rs 26,600 (10.1 inch) and Rs 38,000 (15.6 inch)'), ('Printer', 'Rs 5,999 for the 80 mm thermal printer'), ('GST', 'QivaLabs is not GST-registered, so these prices carry no GST')])) + \
        sec('FAQ', 'Questions restaurant owners ask.', faq(POS_FAQ), alt=True) + \
        cta('Want to see QivaPOS in your restaurant?', f'Call {POS_PHONE} or {POS_PHONE2}, or send a message. We set up the menu, tables and KOT routing, and train your staff.')

POS_FAQ = [
 ('Does QivaPOS work without internet?', 'Yes. Billing, KOTs, QR ordering and printing run on the restaurant\'s own network, and your data stays on the restaurant\'s own device.'),
 ('What does QivaPOS cost?', 'The software is Rs 35,000 once per outlet as a lifetime licence. Support is free in Year 1, then an annual maintenance contract of 15%, which is Rs 5,250 a year. Devices and the printer are priced separately.'),
 ('Are all modules included?', 'Yes. Inventory, reservations, CRM and loyalty, staff payroll and accounting are all in the licence, on any number of devices at the outlet.'),
 ('Which devices do I need?', 'One counter terminal is enough to start. The 15.6 inch touch terminal can host QivaPOS for every captain phone and kitchen screen. Add 10.1 inch terminals as second billing points, captain stations, kitchen displays or kiosks.'),
 ('Does it integrate with Zomato, Swiggy or Tally?', 'Not yet. Online delivery orders can be entered as delivery orders, and reports export to Excel, CSV or PDF.'),
 ('What does set-up include?', 'Installation, menu and table set-up, KOT routing, staff training and go-live support.')]

def pos_online():
    inc = table([('Modules', 'All included, any number of devices at the outlet'), ('Year 1', 'Support and maintenance free'), ('Year 2 onwards', 'AMC at 15% of the software price: Rs 5,250 a year'),
                 ('Set-up', 'Installation, menu and table set-up, KOT routing, staff training and go-live support'), ('Data', 'Stays on the restaurant\'s own device; works without internet')])
    return head('QivaPOS Online', 'QivaPOS software for restaurants, cafes and hotels.',
        'One licence per outlet gives you billing, kitchen display, QR table ordering, inventory, reservations, CRM, payroll and accounting. Rs 35,000 once, with free support in Year 1.',
        [('/qivapos', 'QivaPOS'), ('/qivapos/online', 'QivaPOS Online')], [('/contact', 'Get QivaPOS', 'btn--primary'), ('/qivapos/devices', 'See devices', 'btn--ghost')],
        [('Rs 35,000 once', 'tag--lime'), ('Lifetime licence', ''), ('18 reports', 'tag--pink')]) + \
        '<div class="container" style="margin-top:-2rem;">' + sub_nav('/qivapos/online') + '</div>' + \
        sec('Features', 'Every module included.', cards(POS_FEATURES), sub='No add-on plans to buy later. Every QivaPOS licence includes all of these.') + \
        sec('Licence', 'What the Rs 35,000 licence covers.', inc, alt=True) + \
        sec('Who it is for', 'Built for the way Indian restaurants work.', cards([
            ('ph-fork-knife', 'Restaurants and cafes', 'Table service, captain ordering, kitchen routing and QR ordering for dine-in.'),
            ('ph-bed', 'Hotels with a restaurant', 'Room-linked dining, bar and kitchen tickets, and GST-ready billing.'),
            ('ph-storefront', 'Quick service and takeaway', 'Fast counter billing, kiosk mode and token-style order flow.')])) + \
        sec('FAQ', 'QivaPOS Online questions.', faq(POS_FAQ), alt=True) + \
        cta('Ready to switch to QivaPOS?', 'Tell us about your outlet. We will confirm devices, set-up and go-live dates.')

def pos_devices():
    dev = f'''<div class="grid grid--2" data-reveal-group>
      <div class="card" data-reveal>{img('touch-15-6.webp', 'QivaPOS Touch 15.6 inch counter terminal showing the owner dashboard', 900, 658)}<span class="tag tag--lime mt-3">Counter terminal</span><h3 class="mt-2">QivaPOS Touch 15.6"</h3><p class="mt-2">The main billing counter. Runs billing, the table map and the owner dashboard, and can host QivaPOS for every phone and kitchen screen at the outlet.</p><p class="stat__value mt-3" style="font-size:2rem;">Rs 38,000</p></div>
      <div class="card" data-reveal>{img('compact-10-1.webp', 'QivaPOS 10.1 inch compact terminal showing the live table map', 620, 912)}<span class="tag tag--pink mt-3">Compact terminal</span><h3 class="mt-2">QivaPOS 10.1" Horizontal / Vertical</h3><p class="mt-2">Use it upright or landscape: a second billing point, captain station, kitchen display or self-order kiosk. Small footprint for busy counters.</p><p class="stat__value mt-3" style="font-size:2rem;">Rs 26,600</p></div>
    </div>'''
    spec = '<div class="grid grid--2" data-reveal-group><div><h3 class="mb-2">Touch 15.6"</h3>' + table([('Display', '15.6 inch, multi-touch'), ('RAM', '4 GB'), ('Processor', '1.3 GHz'), ('Battery', '5200 mAh'), ('Form factor', 'Portable'), ('Usage', 'Restaurant, hotel')]) + '</div><div><h3 class="mb-2">10.1" Compact</h3>' + table([('Display', '10.1 inch'), ('Operating system', 'Android'), ('RAM / Storage', '4 GB / 32 GB'), ('Processor', '1.8 GHz'), ('Machine type', 'All-in-one'), ('Size and weight', '372 x 252 x 291 mm, 5 kg')]) + '</div></div>'
    pr = f'''<div class="split" data-reveal><div><span class="tag tag--cyan">Accessory</span><h3 class="mt-2">80 mm thermal printer</h3><p class="mt-2">3-inch (80 mm) bill and KOT printing, straight from QivaPOS. It can kick open a cash drawer and pairs with either QivaPOS terminal.</p>
      <ul class="check-list mt-3" style="list-style:none;padding:0;display:grid;gap:.6rem;"><li>{ic('ph-check-circle')} Prints customer bills and kitchen order tickets (KOT)</li><li>{ic('ph-check-circle')} Opens the cash drawer on payment</li><li>{ic('ph-check-circle')} Works with the 15.6 inch and 10.1 inch terminals</li><li>{ic('ph-check-circle')} Set up and tested by QivaLabs at go-live</li></ul></div>
      <div class="card"><p class="pixel" style="font-size:.7rem;color:var(--muted);">PRICE</p><p class="stat__value mt-2">Rs 5,999</p><p class="mt-2">80 mm thermal printer, one unit. Add one per printing point: billing counter, kitchen, bar.</p><a href="/contact" class="btn btn--primary mt-3">Order a printer</a></div></div>'''
    return head('QivaPOS Devices', 'POS terminals and printer, supplied by QivaLabs.',
        'Buy the devices and the software from one place. A 15.6 inch counter terminal, a 10.1 inch compact terminal and an 80 mm thermal printer, all set up and ready to bill.',
        [('/qivapos', 'QivaPOS'), ('/qivapos/devices', 'QivaPOS Devices')], [('/contact', 'Get a device quote', 'btn--primary'), ('#printer', 'Printing', 'btn--ghost')],
        [('From Rs 26,600', 'tag--lime'), ('Printer Rs 5,999', ''), ('Runs every module', 'tag--pink')]) + \
        '<div class="container" style="margin-top:-2rem;">' + sub_nav('/qivapos/devices') + '</div>' + \
        sec('Terminals', 'Two terminals, one system.', dev) + \
        sec('Specifications', 'Device specifications.', spec, alt=True) + \
        '<span id="printer"></span>' + sec('Printing', 'Bill and KOT printing.', pr) + \
        sec('Bundle', 'What a typical outlet needs.', cards([('ph-monitor', 'Small cafe', 'One 10.1 inch or 15.6 inch terminal, one printer, and the Rs 35,000 software licence.'),
            ('ph-fork-knife', 'Restaurant', 'A 15.6 inch counter terminal, a printer at the counter and one in the kitchen, plus captain phones.'),
            ('ph-chef-hat', 'Busy kitchen', 'Add 10.1 inch terminals as kitchen displays at Tandoor, Kitchen and Bar.')]), alt=True) + \
        cta('Need a quote for devices and software?', f'Call {POS_PHONE} or {POS_PHONE2} and tell us your outlet size.')

def two_col(items):
    return '<div class="grid grid--2" data-reveal-group>' + ''.join(f'<div class="card" data-reveal><span class="card__icon">{ic(i)}</span><h3 class="mt-3">{esc(t)}</h3><p class="mt-2">{esc(b)}</p></div>' for i, t, b in items) + '</div>'

ERP_IND = [('ph-bed', 'Hotels and resorts', 'Room inventory, bookings, housekeeping, restaurant and banquet billing, purchase and stores, and guest history in one system.'),
 ('ph-fork-knife', 'Restaurants and cafes', 'Recipe costing, stock by outlet, purchase orders, vendor payments and accounts. Pairs with QivaPOS at the counter.'),
 ('ph-shopping-cart', 'Retail and distribution', 'Multi-store stock, barcodes, GST invoicing, purchase and sales returns, and party-wise ledgers.'),
 ('ph-factory', 'Manufacturing', 'Bill of materials, production orders, raw-material stock, costing and dispatch.'),
 ('ph-graduation-cap', 'Schools and coaching', 'Admissions, fee collection, receipts, staff and payroll, with parent updates on WhatsApp.'),
 ('ph-first-aid-kit', 'Clinics and healthcare', 'Appointments, billing, pharmacy stock and staff rosters for clinics and small hospitals.')]
ERP_MOD = [('ph-currency-inr', 'Accounts and GST', 'Ledgers, invoices, GST returns data, expenses, bank reconciliation and P&L.'),
 ('ph-package', 'Inventory and purchase', 'Multi-location stock, purchase orders, vendors, low-stock alerts and batch or expiry tracking.'),
 ('ph-receipt', 'Sales and billing', 'Quotations, sales orders, invoices, payments and customer statements.'),
 ('ph-address-book', 'CRM', 'Leads, follow-ups, customer history and WhatsApp reminders.'),
 ('ph-chart-bar', 'Reports and dashboards', 'Owner dashboard with sales, stock, receivables and profit, exportable to Excel and PDF.'),
 ('ph-shield-check', 'Roles and audit', 'Role-based access, approvals and an audit log of who changed what.')]

def erp():
    return head('Qiva ERP', 'ERP software for hotels, restaurants, retail and more.',
        'Qiva ERP brings accounts, stock, purchase, sales and reporting into one system, set up around how your industry works. Built by QivaLabs in Udaipur and installed on your own business data.',
        [('/qiva-erp', 'Qiva ERP')], [('/contact', 'Request a demo', 'btn--primary'), ('/qiva-hr', 'See Qiva HR', 'btn--ghost')],
        [('Hotels and hospitality', 'tag--lime'), ('GST ready', ''), ('Custom modules', 'tag--pink')]) + \
        sec('Industries', 'Set up for your industry.', cards(ERP_IND), sub='Hotels are our first focus, and the same core fits restaurants, retail, manufacturing, schools and clinics.') + \
        sec('Modules', 'What is inside Qiva ERP.', cards(ERP_MOD), alt=True) + \
        sec('Hotels', 'Qiva ERP for hotels.', two_col([('ph-bed', 'Front office and rooms', 'Room types, rates, availability, check-in and check-out, and folio billing.'),
            ('ph-broom', 'Housekeeping and maintenance', 'Room status, cleaning tasks, and maintenance tickets assigned to staff.'),
            ('ph-fork-knife', 'Restaurant and banquet', 'Kitchen tickets, room-charge posting and event billing. Connects to QivaPOS.'),
            ('ph-package', 'Stores and purchase', 'Linen, kitchen and consumables stock, with purchase orders and vendor payments.')])) + \
        sec('How we work', 'From demo to go-live.', cards([('ph-chats-circle', 'Discovery', 'We map your current process and decide which modules you need.'), ('ph-gear-six', 'Set-up', 'We configure masters, taxes, users and your print formats.'), ('ph-rocket-launch', 'Training and go-live', 'Staff training and support through the first weeks.')]), alt=True) + \
        sec('FAQ', 'Qiva ERP questions.', faq([('Which industries does Qiva ERP suit?', 'Hotels, restaurants and cafes, retail and distribution, manufacturing, schools and coaching, and clinics. We configure the modules to match your industry.'),
            ('Can it connect to QivaPOS?', 'Yes. Restaurant and banquet sales from QivaPOS can flow into the ERP for stock, accounts and reporting.'),
            ('Is pricing fixed?', 'Pricing depends on the modules and the number of outlets or users. We send a written scope and fixed quote within 48 hours of the demo.'),
            ('Can you customise it?', 'Yes. QivaLabs is a software agency, so custom modules, reports and integrations can be added. See our <a>CRM and ERP service</a>.'.replace('<a>', '').replace('</a>', ''))]), ) + \
        cta('See Qiva ERP for your business.', 'Tell us your industry and number of outlets. We will arrange a demo and send a fixed quote.')

HR_MOD = [('ph-user-plus', 'Employee records', 'Profiles, documents, joining and exit, all in one place.'),
 ('ph-calendar-check', 'Attendance', 'PIN, mobile or face-based clock-in, shifts and overtime. Pairs with our FaceAttend product.'),
 ('ph-airplane', 'Leave management', 'Leave types, balances, requests and approvals.'),
 ('ph-currency-inr', 'Payroll', 'Salary from hours worked, allowances, deductions, advances and payslips.'),
 ('ph-clock-countdown', 'Shift rosters', 'Weekly rosters by department, with swaps and coverage view.'),
 ('ph-file-text', 'Letters and compliance', 'Offer and experience letters, and records ready for PF and ESI filing.')]
def hr():
    return head('Qiva HR', 'HR and payroll software for hotels and growing teams.',
        'Qiva HR handles attendance, leave, shifts and payroll for businesses with shift-based staff. Built for hotels, restaurants, retail, schools and factories.',
        [('/qiva-hr', 'Qiva HR')], [('/contact', 'Request a demo', 'btn--primary'), ('/qiva-erp', 'See Qiva ERP', 'btn--ghost')],
        [('Attendance to payslip', 'tag--lime'), ('Shift ready', ''), ('Pairs with Qiva ERP', 'tag--pink')]) + \
        sec('Modules', 'Everything from attendance to payslip.', cards(HR_MOD)) + \
        sec('Industries', 'Built for shift-based teams.', cards([
            ('ph-bed', 'Hotels', 'Front office, housekeeping, kitchen and service staff on rotating shifts, with overtime and tip or service-charge splits.'),
            ('ph-fork-knife', 'Restaurants and cafes', 'Kitchen and floor rosters, clock-in at the counter and payroll from hours worked.'),
            ('ph-shopping-cart', 'Retail', 'Store-wise attendance, targets and incentives, and multi-branch payroll.'),
            ('ph-factory', 'Factories', 'Shift and overtime tracking for large worker counts, with contract labour records.'),
            ('ph-graduation-cap', 'Schools and coaching', 'Teaching and non-teaching staff, leave, and monthly payroll.'),
            ('ph-first-aid-kit', 'Clinics', 'Doctor and staff rosters, on-call duty and payroll.')]), alt=True) + \
        sec('FAQ', 'Qiva HR questions.', faq([('Does Qiva HR include payroll?', 'Yes. Payroll is calculated from attendance and hours worked, with allowances, deductions, advances and payslips.'),
            ('Can staff clock in with a face scan?', 'Yes. Qiva HR can work with QivaLabs FaceAttend face recognition attendance.'),
            ('Does it work with Qiva ERP and QivaPOS?', 'Yes. Staff and payroll data can sit alongside accounts and stock in Qiva ERP, and PIN clock-in is already part of QivaPOS.'),
            ('How is it priced?', 'Pricing depends on the number of employees and modules. Contact us for a fixed quote within 48 hours.')])) + \
        cta('See Qiva HR in action.', 'Tell us your team size and industry, and we will arrange a demo.')

def ld(name, url, desc, extra=None):
    d = {"@context": "https://schema.org", "@type": "Product", "name": name, "url": url, "description": desc, "brand": {"@type": "Brand", "name": "QivaLabs"}}
    if extra: d.update(extra)
    return d
POS_OFFER = lambda p: {"offers": {"@type": "Offer", "priceCurrency": "INR", "price": p, "availability": "https://schema.org/InStock"}}

def pages(SITE):
    return [
     ('/qivapos', 'QivaPOS | Restaurant POS Software and Devices India | QivaLabs', 'QivaPOS is a restaurant POS that works offline. Rs 35,000 one-time licence, billing, kitchen display, QR ordering, inventory and payroll. Devices from Rs 26,600.', pos_hub(), [ld('QivaPOS', SITE + '/qivapos', 'Restaurant POS software and devices that keep working without internet.', POS_OFFER('35000'))]),
     ('/qivapos/online', 'QivaPOS Online | Restaurant Billing Software, Rs 35,000 One-Time | QivaLabs', 'QivaPOS software: GST billing, UPI QR, kitchen display, QR ordering, inventory, CRM and payroll. Rs 35,000 once per outlet, free support in Year 1.', pos_online(), [ld('QivaPOS Online', SITE + '/qivapos/online', 'Restaurant POS software with every module included.', POS_OFFER('35000'))]),
     ('/qivapos/devices', 'QivaPOS Devices | 15.6 inch and 10.1 inch POS Terminals and Printer | QivaLabs', 'QivaPOS terminals: 15.6 inch touch counter terminal Rs 38,000, 10.1 inch compact terminal Rs 26,600, and 80 mm thermal printer Rs 5,999.', pos_devices(), [ld('QivaPOS Touch 15.6 inch', SITE + '/qivapos/devices', 'Counter POS terminal with 15.6 inch multi-touch display.', POS_OFFER('38000')), ld('QivaPOS 10.1 inch compact terminal', SITE + '/qivapos/devices', 'Compact Android all-in-one POS terminal.', POS_OFFER('26600')), ld('80 mm thermal printer for QivaPOS', SITE + '/qivapos/devices#printer', 'Bill and KOT printer with cash drawer support.', POS_OFFER('5999'))]),
     ('/qiva-erp', 'Qiva ERP | ERP Software for Hotels, Restaurants and Retail | QivaLabs', 'Qiva ERP: accounts, GST, inventory, purchase, sales and reports for hotels, restaurants, retail, manufacturing, schools and clinics. Demo and fixed quote in 48 hours.', erp(), [ld('Qiva ERP', SITE + '/qiva-erp', 'ERP software for hotels, restaurants, retail and other industries.')]),
     ('/qiva-hr', 'Qiva HR | HR, Attendance and Payroll Software for Hotels | QivaLabs', 'Qiva HR: attendance, leave, shift rosters and payroll for hotels, restaurants, retail, schools and factories. Pairs with Qiva ERP and QivaPOS.', hr(), [ld('Qiva HR', SITE + '/qiva-hr', 'HR, attendance and payroll software for shift-based teams.')]),
    ]
