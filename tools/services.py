"""Service catalogue: one entry per /services/<slug> page.

Copy follows the QivaLabs voice (plain, specific, no filler). Prices live in
pricing.py; `starts` says what the starting price buys and `drivers` says what
pushes it up, so every page can answer "how much does it cost?".

Body text is Markdown.
"""

CATEGORIES = ['Software Development', 'AI & Automation', 'Digital & Marketing', 'IT Infrastructure', 'Support & Consulting']

SERVICES = [
# ---------------------------------------------------------------- Digital & Marketing
dict(
 slug='website-design-development', cat='Digital & Marketing', icon='ph-browser',
 name='Website Design and Development',
 title='Website Design & Development Company | QivaLabs',
 desc='Website design and development for businesses in the USA, UK, Australia, Europe, UAE and India. Fast, mobile-first sites built to rank and convert.',
 h1='Website Design and Development Company',
 tagline='A fast website that turns visitors into enquiries.',
 card='A fast website that turns visitors into enquiries.',
 keywords=['website design company', 'website development company', 'website development cost', 'business website design', 'web design agency'],
 starts='a 5-page business website: mobile-first design, contact form, basic SEO and hosting setup',
 drivers='The number of pages, custom design versus a refined template, copywriting, bookings or payments, a CMS your team edits, and a second language.',
 body='''
For most businesses, the website is the first place a customer looks after hearing your name. If it's slow, awkward on a phone or unclear about what you do, they leave within seconds.

We build sites for businesses in the USA, UK, Australia, Europe and the UAE, from founders with their first product to established companies. Recent work includes a sixteen-page catalogue site for [Wee Care Solutions](/portfolio) in Texas and a product site for Stashfin's appliance range in the US.

Before any design, we work out who visits your site, what you want them to do and what they need to hear first. Those answers shape the page structure, the content and the look.

We build on Next.js and React with a headless CMS, or on WordPress or Webflow when that suits you better. Technical SEO is built in from the start: clean heading structure, structured data, optimised images and fast load times. If you want to edit pages yourself, we set up a CMS that needs no developer.

We also build campaign landing pages, sites for businesses with several locations, and portfolio sites. After launch, our [maintenance plans](/services/maintenance-amc) keep the site secure and up to date.
''',
 includes=['Custom mobile-first design', 'Build on Next.js, React, WordPress or Webflow', 'CMS for editing your own content', 'Landing and lead capture pages', 'Contact forms and lead routing', 'Technical SEO setup (meta tags, schema, sitemap)', 'Page speed work (Core Web Vitals)', 'Hosting and deployment (Vercel, Netlify, cPanel)'],
 faq=[('Can I edit the website myself?', 'Yes. We build with a headless CMS, WordPress or Webflow, so you can change text, images and pages without a developer.'), ('Which platform do you build websites on?', 'We use Next.js and React with a headless CMS for speed and flexibility, or WordPress or Webflow when that suits your team better. We recommend one after we know who will update the site and how often.')],
 related=['ecommerce-solutions', 'ui-ux-design', 'seo-performance-optimization', 'hosting-domain-management'],
),
dict(
 slug='ecommerce-solutions', cat='Digital & Marketing', icon='ph-shopping-cart',
 name='E-commerce Development',
 title='Ecommerce Website Development: Shopify & Custom | QivaLabs',
 desc='Shopify, WooCommerce and custom online stores with payments, inventory, shipping and multi-currency checkout. Registered Shopify Partner.',
 h1='E-commerce Development: Shopify and Custom Stores',
 tagline='An online store built to sell, from your first product to your thousandth.',
 card='An online store built to sell, from your first product to your thousandth.',
 keywords=['ecommerce website development', 'shopify store development', 'shopify developer', 'ecommerce website cost', 'online store development'],
 starts='a Shopify store on a premium theme, set up with your products, payments, shipping and taxes',
 drivers='A custom theme or headless build, the size of the catalogue, product options, integrations with your ERP or courier, multiple currencies and marketplace syncs.',
 body='''
Store templates work until your catalogue grows, your tax and shipping rules get specific, or you need a checkout that works differently. We build Shopify stores as a registered Shopify Partner, WooCommerce stores with custom extensions, and fully custom platforms when you need your own logic.

We've built stores for fashion brands, electronics retailers, food businesses, B2B suppliers and craft makers in the US and India. For a Shopify store, see [Shopify development](/services/shopify-development). Our guide to [Shopify store cost](/blog/shopify-store-cost-2026) covers what you'll pay to build and run one.

We set the store up for the market you sell in. For US, UK and European stores, that's Stripe, PayPal and Apple Pay with sales tax or VAT. For Indian stores, it's UPI, net banking, GST billing, Hindi and English catalogues and cash on delivery.

Most shoppers arrive on a phone, so we design for mobile first. Product pages get clear photos, short specs, an obvious buy button and the reviews and guarantees that make people trust you.

Behind the storefront we build inventory and order management, shipping integrations (Shiprocket, Delhivery or custom), customer accounts, wishlists, discount rules and analytics. When you're ready to grow, we add email capture, abandoned-cart recovery, reviews, loyalty schemes and a sales dashboard.
''',
 includes=['Mobile-first storefront design', 'Shopify, WooCommerce or headless build', 'Product catalogue and categories', 'Payments (Stripe, Razorpay, PayU, UPI)', 'GST, VAT and sales tax setup', 'Shipping integration (Shiprocket, Delhivery, custom)', 'Order and inventory management', 'Abandoned-cart recovery and email automation'],
 faq=[('Should I choose Shopify, WooCommerce or a custom store?', 'Shopify suits most brands because hosting, security and checkout are handled for you. WooCommerce suits stores already on WordPress. A custom build makes sense when your pricing, checkout or stock rules do not fit either. See our [Shopify development](/services/shopify-development) page.'), ('Can one store sell in several currencies?', 'Yes. We set up multi-currency checkout with the payment methods, VAT, GST or sales tax each market needs.')],
 related=['website-design-development', 'payment-gateway-integration', 'digital-marketing', 'custom-software-development'],
),
dict(
 slug='ui-ux-design', cat='Digital & Marketing', icon='ph-hand-tap',
 name='UI/UX Design',
 title='UI/UX Design Agency for Apps & Websites | QivaLabs',
 desc='UI/UX design for apps, SaaS products and websites: research, wireframes, design systems and clickable Figma prototypes your developers can build from.',
 h1='UI/UX Design Services',
 tagline='Screens people understand on the first try.',
 card='Screens people understand on the first try.',
 keywords=['ui ux design agency', 'app design company', 'figma prototype', 'ux design services', 'product design'],
 starts='wireframes and high-fidelity Figma designs for up to 10 screens',
 drivers='The number of screens, user research and testing rounds, a full design system, and mobile, tablet and desktop versions.',
 body='''
The team that built a product rarely sees its UX problems. Users see them straight away, and they show up as high bounce rates, low engagement and complaints about confusing screens.

We start with the people who'll use it. For new products, that means interviews, a look at competitors and user personas. For existing products, we run usability tests to see where people get stuck.

Next comes the information architecture: how content and features are organised and labelled. We test the navigation with real users before it's fixed, because a structure problem here affects every screen.

Then we design. Wireframes set the layout and hierarchy. High-fidelity Figma designs specify every detail, including colours, type, spacing and the states people forget: empty, loading, error and interaction states. Developers don't have to guess.

For larger products, we build clickable Figma prototypes and test them with users before any code is written, which is when design problems are cheapest to fix. We also build design systems: a shared library of components and rules that keeps the product consistent and makes new screens faster to build.
''',
 includes=['User research and personas', 'Information architecture and user flows', 'Wireframes (low and mid fidelity)', 'High-fidelity UI design in Figma', 'Clickable prototypes for user testing', 'Design system and component library', 'Responsive design for mobile, tablet and desktop', 'Developer handoff with detailed specs'],
 related=['website-design-development', 'mobile-app-development', 'branding-identity', 'saas-product-development'],
),
dict(
 slug='branding-identity', cat='Digital & Marketing', icon='ph-flag',
 name='Branding and Identity',
 title='Branding & Logo Design Agency | Brand Identity | QivaLabs',
 desc='Logo design, colour palette, typography, brand guidelines and brand voice for new businesses, rebrands and brands that have drifted.',
 h1='Branding and Identity Design Services',
 tagline='A logo, colours and voice that people remember and recognise.',
 card='A logo, colours and voice that people remember and recognise.',
 keywords=['branding agency', 'logo design company', 'brand identity design', 'brand guidelines', 'rebranding'],
 starts='a logo with secondary and icon versions, a colour palette, typography and a short style guide',
 drivers='Brand strategy workshops, naming, the number of logo concepts, stationery and social templates, and a full brand voice guide.',
 body='''
A generic logo or a website that looks different from your brochure makes a good business look less trustworthy. People judge quickly, and your brand is often the first thing they judge.

We start with research: your market, your competitors and, most of all, the customers you want to win. From that we agree the position you want to own, and every design choice follows from it.

You get a primary logo with secondary and icon versions, a colour palette with rules for using it, a type system and supporting graphic elements. It all goes into a style guide your team and suppliers can follow without asking us.

We also write down how your brand sounds: how you word emails, social posts, proposals and ads, so a pitch deck and an Instagram caption sound like the same company.

We work with new businesses, companies rebranding after a change of direction, and brands whose look has drifted over the years.
''',
 includes=['Brand strategy and positioning workshop', 'Logo design (primary, secondary and icon versions)', 'Colour palette with usage rules', 'Typography selection and pairing', 'Brand style guide', 'Business card, letterhead and stationery', 'Social media profile and cover templates', 'Brand voice and tone guidelines'],
 related=['digital-marketing', 'ui-ux-design', 'website-design-development', 'seo-performance-optimization'],
),
dict(
 slug='seo-performance-optimization', cat='Digital & Marketing', icon='ph-gauge',
 name='SEO and Site Speed',
 title='SEO Services: Technical SEO, Local SEO & Site Speed | QivaLabs',
 desc='Technical SEO, local SEO, Core Web Vitals and content for businesses that want more search traffic, plus the structured data AI search tools read.',
 h1='SEO and Website Performance Services',
 tagline='Faster pages and better rankings, so more of your current traffic converts.',
 card='Faster pages and better rankings, so more search traffic turns into enquiries.',
 keywords=['seo services', 'seo agency', 'technical seo', 'local seo', 'seo cost per month', 'ai search optimization'],
 starts='monthly technical SEO, on-page fixes, Google Business Profile upkeep and a report for one site',
 drivers='The size of the site, how competitive your keywords are, how many locations you serve, and how much new content you want each month.',
 body='''
Google uses Core Web Vitals (Largest Contentful Paint, Cumulative Layout Shift and Interaction to Next Paint) to rank pages. A slow site frustrates visitors and ranks lower.

This service is for businesses that already have a website, and often plenty of content, but aren't getting the search traffic they expected. Our technical audit checks:

- What blocks Google from crawling (robots.txt, stray noindex tags)
- What Google has indexed compared with what exists
- Duplicate content and canonical tags
- Structured data (JSON-LD) and its errors
- Internal links and orphan pages
- Heading structure, image alt text and file names
- URL structure, redirect chains, mobile usability and page speed

Then we fix what we find. We remove render-blocking resources, convert images to WebP or AVIF, lazy-load images below the fold, shrink JavaScript bundles, set up caching and a CDN, and tune database queries on heavier sites.

If you serve a city or region, we work on local SEO so you appear in Google Maps and local results. We also set up the structured data and llms.txt file that help AI search tools such as ChatGPT and Perplexity read your site correctly.

On content, we find keywords you're missing, improve existing pages for the searches that matter and write briefs for new pages.
''',
 includes=['Technical SEO audit with a prioritised fix list', 'Core Web Vitals and Lighthouse improvements', 'Structured data (JSON-LD) and llms.txt', 'Local SEO and Google Business Profile', 'Image and JavaScript optimisation', 'Internal linking and crawl structure', 'Google Search Console setup and error fixes', 'Monthly SEO report'],
 related=['digital-marketing', 'website-design-development', 'hosting-domain-management', 'branding-identity'],
),
dict(
 slug='digital-marketing', cat='Digital & Marketing', icon='ph-megaphone',
 name='Digital Marketing',
 title='Digital Marketing Agency: Google Ads, Meta Ads & SEO | QivaLabs',
 desc='SEO, Google and Meta ads, content, social and email marketing for growing businesses, measured by the leads and sales they bring in.',
 h1='Digital Marketing Services',
 tagline='Ads, content and search work, measured by the leads and sales they bring in.',
 card='Ads, content and search work, measured by the leads and sales they bring in.',
 keywords=['digital marketing agency', 'google ads management', 'meta ads agency', 'social media marketing', 'performance marketing'],
 starts='management of one ad channel (Google or Meta) with tracking and a monthly report; ad spend is paid by you directly',
 drivers='The number of channels, ad spend under management, content and creative volume, and how many markets or languages you target.',
 body='''
Many small businesses pay for a website and then get no traffic, no leads and no sales from it. People search before they buy, and if you don't show up, a competitor gets the call.

We start by learning who your customers are, what they search for and who you're up against. Then we plan the channels that fit: SEO, Google and Meta ads, content, social media and email. We're enrolled as an agency in Meta's partner program.

Every campaign is tied to a result you can count: form fills, calls, purchases or qualified leads. Each month you get a report showing what that spend brought in and what we'll change next. Likes and impressions don't count as results.

If you serve a city or region, we focus on local SEO so you appear in Google Maps and local results. For B2B companies, we build LinkedIn and content plans that get you known in your field and shorten the sales cycle.
''',
 includes=['SEO: technical, on-page and off-page', 'Google Ads (Search, Display, YouTube)', 'Meta Ads (Facebook and Instagram)', 'Content marketing and blog planning', 'Social media management (LinkedIn, Instagram, Facebook)', 'Local SEO and Google Business Profile', 'Email campaigns', 'Analytics setup, tracking and monthly reports'],
 related=['seo-performance-optimization', 'branding-identity', 'website-design-development', 'ecommerce-solutions'],
),
# ---------------------------------------------------------------- Software Development
dict(
 slug='mobile-app-development', cat='Software Development', icon='ph-device-mobile',
 name='Mobile App Development',
 title='Mobile App Development Company: iOS, Android, Flutter | QivaLabs',
 desc='iOS, Android and Flutter app development for businesses in the USA, UK, Australia, Europe, Dubai and India, from Figma prototype to App Store launch.',
 h1='Mobile App Development: iOS, Android and Flutter',
 tagline='iOS and Android apps people keep on their phones.',
 card='iOS and Android apps people keep on their phones.',
 keywords=['mobile app development company', 'app development company', 'app development cost', 'flutter app development', 'react native development', 'ios app developers', 'android app development'],
 starts='a simple app with little or no backend, such as a catalogue, menu or event app, on iOS and Android',
 drivers='User accounts, payments, an admin panel, real-time features like chat or tracking, integrations, and whether you need native Swift and Kotlin instead of one cross-platform codebase.',
 body='''
A bad app does more harm than no app. It annoys users, makes your brand look careless and wastes the budget. Plenty of apps are deleted within weeks of launch.

We build internal tools, customer apps, field apps for sales and operations teams, and multi-sided marketplaces. For most projects we use React Native, with one codebase for iOS and Android. We use Flutter when the design has to look exactly the same on both platforms, and native Swift or Kotlin when you need features or performance only native code gives.

We design before we build. Changing direction after coding starts is expensive, so we first build clickable prototypes of the main screens in Figma. Your team taps through them and gives feedback before any code is written.

We also build the back end: REST or GraphQL APIs, sign-in, push notifications and analytics. We handle submission to the Apple App Store and Google Play, including each store's review rules. After launch, we set up crash reports and analytics in Firebase or Sentry and keep releasing updates.

Read our guides to [app development cost in 2026](/blog/app-development-cost-2026) and [building an app in Dubai](/blog/mobile-app-development-dubai-guide).
''',
 includes=['iOS and Android development', 'React Native or Flutter cross-platform apps', 'UX wireframes and Figma prototypes', 'Back-end APIs for mobile', 'Push notifications', 'App Store and Google Play submission', 'Crash reports and analytics (Firebase, Sentry)', 'Post-launch maintenance and updates'],
 faq=[('Should I build a native or a cross-platform app?', 'Cross-platform is the right choice for most business apps. React Native or Flutter runs one codebase on iPhone and Android. We use native Swift or Kotlin when an app needs features or performance only native code gives.'), ('Do you submit the app to the App Store and Google Play?', 'Yes. We handle submission to both stores, including their review rules, and set up crash reports and analytics after launch.')],
 related=['custom-software-development', 'ui-ux-design', 'api-development-integration', 'quality-assurance-testing'],
),
dict(
 slug='custom-software-development', cat='Software Development', icon='ph-code',
 name='Custom Software Development',
 title='Custom Software Development Company | QivaLabs',
 desc='Custom software for startups and growing businesses: web apps, portals, billing engines and internal tools, built in phases by one senior team.',
 h1='Custom Software Development Company',
 tagline="Software that fits the way you already work, so you don't bend to fit the software.",
 card="Software that fits the way you already work, so you don't bend to fit the software.",
 keywords=['custom software development company', 'custom software development', 'web application development', 'software development cost', 'offshore software development india'],
 starts='a small internal tool or portal with logins, roles and one core workflow',
 drivers='The number of workflows and user roles, integrations with other systems, reporting, and how much existing data has to be moved across.',
 body='''
Packaged software makes you change your process to suit it. You pay for features you never use and work around the ones it doesn't have.

We've built custom software for manufacturing, distribution, finance, healthcare, education, logistics and retail businesses in the US and India. Examples include internal operations platforms, commission and billing engines, customer self-service portals, inventory and supply chain tools, and approval workflows.

Every project starts with discovery. We map your processes, find where work gets stuck and write down exactly what the software has to do.

Then we build in phases. The workflows that matter most come first, so your team is using working software early instead of waiting for one big launch. What we build next depends on what users tell us, and working this way keeps the budget under control.

We use React and Next.js on the front end, Node.js or Python on the back end, PostgreSQL or MySQL for data, and AWS or Google Cloud for hosting. We pick them because they're easy to maintain over the long term. Every project ends with full documentation and a handover session with your team, and all code and IP are assigned to you.
''',
 includes=['Requirements discovery and process mapping', 'System architecture and technical design', 'Phased development (front end and back end)', 'Database design', 'APIs and third-party integrations', 'User acceptance testing (UAT)', 'Deployment and go-live support', 'Documentation and handover'],
 faq=[('When is custom software better than an off-the-shelf tool?', 'Custom software makes sense when your process is what sets you apart, or when every ready tool forces your team into workarounds. If a ready product covers most of what you need, it is usually cheaper and faster, and we will say so.'), ('What technology do you build with?', 'React and Next.js on the front end, Node.js or Python on the back end, PostgreSQL or MySQL for data, and AWS or Google Cloud for hosting.')],
 related=['enterprise-web-applications', 'api-development-integration', 'saas-product-development', 'crm-erp-solutions'],
),
dict(
 slug='crm-erp-solutions', cat='Software Development', icon='ph-stack',
 name='CRM and ERP Software',
 title='Custom CRM & ERP Software Development | QivaLabs',
 desc='Custom CRM and ERP development and Zoho implementation for small and mid-sized businesses: sales, stock, billing and reports in one system.',
 h1='Custom CRM and ERP Development',
 tagline='Sales, stock, accounts and operations in one system that grows with you.',
 card='Sales, stock, accounts and operations in one system that grows with you.',
 keywords=['erp software development', 'crm development company', 'zoho implementation partner', 'erp for small business', 'custom erp cost'],
 starts='a Zoho CRM setup with your sales pipeline, custom fields, automations and data import',
 drivers='Custom modules beyond Zoho, the number of users and branches, inventory and accounting depth, integrations, and data migration from older systems.',
 body='''
When sales live in one tool, stock in another and invoices in a third, nobody knows the real numbers and someone spends every month-end reconciling them by hand.

We start by mapping how your business runs: how leads come in, how orders move, how stock is tracked, how invoices go out and how you measure results. Only then do we recommend what to build or buy.

For many clients, Zoho CRM or Zoho One is the right base. It covers CRM, Books, Inventory, Projects and Desk, and most of it can be configured without heavy custom work. We set up Zoho with custom modules, automations and connections to your other tools.

When your workflows are unusual, which is common in specialised industries, we build custom CRM or ERP modules instead. For hotels, restaurants and shops, our own [Qiva ERP](/qiva-erp) and [QivaPOS](/qivapos) can be a cheaper starting point.

Whichever route you take, we move your data across from the old system, train your team and support you as you use more of the system. Not sure which you need? Read [CRM vs ERP](/blog/crm-vs-erp-which-does-your-business-need).
''',
 includes=['Process mapping and system selection', 'Zoho CRM or Zoho One setup', 'Custom CRM or ERP modules', 'Sales pipeline and lead management', 'Inventory and order management', 'Billing, invoicing and finance modules', 'Data migration from your current systems', 'Team training and ongoing support'],
 related=['custom-software-development', 'business-automation', 'api-development-integration', 'ai-integrated-automation'],
),
dict(
 slug='saas-product-development', cat='Software Development', icon='ph-rocket-launch',
 name='SaaS Product Development',
 title='SaaS Development Company: MVP to Launch | QivaLabs',
 desc='SaaS development for founders: MVP scoping, multi-tenant architecture, Stripe subscriptions and launch, with a fixed price for the first version.',
 h1='SaaS Product Development Services',
 tagline='From idea to paying subscribers, with a team that thinks like a co-founder.',
 card='From idea to paying subscribers, with a team that thinks like a co-founder.',
 keywords=['saas development company', 'mvp development', 'saas mvp cost', 'startup app development', 'multi-tenant saas'],
 starts='an MVP with sign-up, Stripe subscriptions, a tenant admin area and one core feature',
 drivers='The number of core features, usage-based billing, enterprise sign-in (SSO), integrations and compliance requirements.',
 body='''
The decisions you make in the first three to six months of a SaaS product, about data structure, multi-tenancy, sign-in, billing and deployment, will help or hold back your growth for years. They're also easy to get wrong when you're racing to launch.

We work with founders who need a technical team to build their product from scratch. Discovery covers more than a feature list. We look at the job your customers are hiring the product to do, the smallest version that delivers it, and which technical decisions have to be made now versus later. We'll push back on scope when it's too big. Overbuilding the MVP is one of the most common and expensive mistakes we see founders make.

SaaS needs specific architecture:

- Multi-tenancy, with either a schema per tenant or row-level isolation
- Tenant-aware sign-in with JWT and role-based access
- Stripe subscriptions, with webhooks for every billing event
- Tenant admin and settings
- Usage metering if you charge by usage
- Onboarding that gets new customers to value quickly

For B2B products, we also build the internal tools you'll need to run the business: an admin dashboard for managing customers and fixing problems, customer health tracking, automated onboarding emails and webhooks for enterprise integrations. We run our own SaaS products too, including [WaitJI AI](/portfolio).
''',
 includes=['SaaS architecture (multi-tenancy, sign-in, billing)', 'MVP scope and product roadmap', 'Front end (React, Next.js)', 'Back-end APIs (Node.js, Python)', 'Subscription billing (Stripe)', 'Customer admin dashboard and settings', 'Onboarding flow design and build', 'Usage analytics and customer health tracking'],
 related=['custom-software-development', 'enterprise-web-applications', 'devops-infrastructure', 'ui-ux-design'],
),
dict(
 slug='enterprise-web-applications', cat='Software Development', icon='ph-users-three',
 name='Enterprise Web Applications',
 title='Enterprise Web Application Development | QivaLabs',
 desc='Enterprise web applications with role-based access, SSO, audit trails, real-time dashboards and load testing, built on Next.js, Node.js and PostgreSQL.',
 h1='Enterprise Web Application Development',
 tagline='Web platforms for large teams, heavy workloads and complex permissions.',
 card='Web platforms for large teams, heavy workloads and complex permissions.',
 keywords=['enterprise web application development', 'enterprise software development', 'web portal development', 'b2b platform development'],
 starts='a first phase with role-based access, SSO, audit logs and one core module',
 drivers='The number of modules and roles, legacy integrations, uptime and compliance requirements, and expected load.',
 body='''
Large organisations need things a normal web app doesn't have: many user roles, many people online at once, connections to old systems, audit trails and steady performance under load.

We've built platforms like this for manufacturing, financial services, logistics, healthcare administration and professional services firms. Beyond features, these projects need uptime, data security, compliance, speed at scale and code that a new developer can pick up years later.

We design the architecture before writing code: how data moves between services, where the components divide, how the system scales, how sign-in and permissions work and how it recovers from a disaster. Decisions made at this stage save expensive rewrites later.

We build with Next.js, Node.js, PostgreSQL and Redis, on AWS or Google Cloud managed through Terraform. CI/CD pipelines with automated tests let us release often and roll back quickly.

Security runs through the whole build: role-based access with fine-grained permissions, encryption for sensitive data, full audit logs and security reviews during development.
''',
 includes=['Architecture design and technical spec', 'Role-based access control (RBAC)', 'High-availability infrastructure', 'Real-time features (WebSockets, live dashboards)', 'Audit logs and compliance reports', 'SSO and enterprise sign-in (SAML, OAuth)', 'Performance tuning and load testing', 'CI/CD pipeline and automated tests'],
 related=['custom-software-development', 'crm-erp-solutions', 'cloud-solutions-migration', 'devops-infrastructure'],
),
dict(
 slug='loan-origination-software', cat='Software Development', icon='ph-currency-inr',
 name='Loan Origination Software',
 title='Loan Origination Software (LOS) Development | QivaLabs',
 desc='Loan origination software for NBFCs, MFIs and digital lenders: onboarding, Aadhaar and PAN KYC, bureau checks, approvals, e-sign and disbursal.',
 h1='Loan Origination Software Development',
 tagline='Take a loan from application to disbursement in one digital system.',
 card='Take a loan from application to disbursement in one digital system.',
 keywords=['loan origination software', 'los software for nbfc', 'digital lending platform', 'loan management software development'],
 starts='a first release covering online applications, KYC, credit rules and approvals',
 drivers='The number of loan products, bureau and bank integrations, credit-scoring logic, collections and the volume you need to handle.',
 body='''
Manual loan processing is slow and expensive, and mistakes creep in. For NBFCs, MFIs and digital lenders, paper files and patchy software also create compliance risk and cap how much you can lend.

Indian lending is moving online quickly, pushed by RBI's digital lending guidelines, rising MSME credit demand and fintech-first NBFCs. We've built LOS platforms for NBFCs and microfinance organisations that follow the applicable RBI rules and are quick to use for loan officers and borrowers alike.

A typical platform covers:

1. Online applications on web and mobile
2. Automatic KYC through Aadhaar, PAN, DigiLocker and bureau checks
3. Credit scoring rules you can configure, using CIBIL, Experian or CRIF data and alternative data
4. Multi-level approvals with delegation rules
5. Sanction letters and loan agreements generated automatically, with e-sign
6. Disbursement to bank accounts through NEFT or IMPS
7. EMI schedules, collection tracking and overdue management

Every action is logged, data is encrypted in storage and in transit, and the full audit trail is ready for a regulator. Role-based access means loan officers, credit analysts, branch managers and compliance staff each see only what their job needs. The platform connects to your core banking system through documented APIs, and we also build auto loan workflows.
''',
 includes=['Loan application portal (web and mobile)', 'KYC integration (Aadhaar, PAN, DigiLocker)', 'Credit bureau integration (CIBIL, Experian, CRIF)', 'Configurable credit scoring and decision engine', 'Multi-level approval workflows', 'Document generation and e-sign', 'Disbursement and bank API integration', 'EMI schedules, collections and overdue tracking'],
 related=['custom-software-development', 'enterprise-web-applications', 'api-development-integration', 'payment-gateway-integration'],
),
dict(
 slug='api-development-integration', cat='Software Development', icon='ph-gear-six',
 name='API Development and Integration',
 title='API Development & Integration Services | QivaLabs',
 desc='Custom REST and GraphQL APIs and integrations: Shopify to Tally, Zoho to WhatsApp, ERP to Amazon and more, with retries, logging and monitoring.',
 h1='API Development and Integration Services',
 tagline='Get your systems sharing data so nobody copies numbers between them by hand.',
 card='Get your systems sharing data so nobody copies numbers between them by hand.',
 keywords=['api development company', 'api integration services', 'rest api development', 'graphql api development'],
 starts='one custom API, or an integration between two systems with retries and logging',
 drivers='The number of systems and endpoints, older systems with no API, data volume, and real-time versus scheduled sync.',
 body='''
When your tools don't talk to each other, someone types the same order into three systems, reports have to be built by hand and work waits on whoever moves the data. We build the APIs and connections that make the data move on its own.

We build custom REST and GraphQL APIs that open your data and functions to other systems, your mobile apps or your partners. We also connect third-party services through their own APIs, webhooks and OAuth sign-in. Older systems with no API can still be connected, through the database, a middleware adapter or screen scraping.

Typical projects:

- Shopify to Tally or Zoho Books
- Zoho CRM to WhatsApp or Twilio
- A custom ERP to Flipkart or Amazon listings
- Payment gateways to order management
- Field service apps to back-office databases

Connections fail sometimes, so we build for that. Failed calls retry automatically. Messages that still can't be processed go to a dead-letter queue instead of disappearing. Health checks and alerts tell us when something stops, and detailed logs make the fix quick.
''',
 includes=['REST and GraphQL API design and build', 'Third-party API integration (Zoho, Razorpay, WhatsApp and others)', 'Webhooks and event-driven integration', 'Middleware and data transformation', 'Authentication and security (OAuth2, API keys, JWT)', 'API documentation (Swagger/OpenAPI)', 'Error handling, retries and dead-letter queues', 'Integration monitoring and health dashboards'],
 related=['custom-software-development', 'business-automation', 'payment-gateway-integration', 'third-party-system-integration'],
),
dict(
 slug='third-party-system-integration', cat='Software Development', icon='ph-arrow-square-out',
 name='Third-Party Integration',
 title='Third-Party System Integration Services | QivaLabs',
 desc='Connect Salesforce, HubSpot, Zoho, Tally, SAP Business One, Shopify, WhatsApp and more, with monitored integrations that keep your data in sync.',
 h1='Third-Party System Integration Services',
 tagline='Connect the tools you already pay for so data flows between them.',
 card='Connect the tools you already pay for so data flows between them.',
 keywords=['system integration services', 'crm integration', 'erp integration', 'zapier make integration', 'tally integration'],
 starts='a two-way sync between two tools, such as Shopify and your accounting software',
 drivers='How many tools are involved, whether one of them is a legacy system, data volume and the business rules for resolving conflicts.',
 body='''
Every new tool adds another copy of your data. Customers end up recorded twice, orders get retyped into the inventory system, and a monthly report means pulling spreadsheets from five places.

We connect the tools you already have, from a simple two-way sync between a CRM and an accounting package to links between your store, logistics partners, ERP and finance systems, for businesses in the US, UK, India and elsewhere.

Simple jobs, like Shopify orders into Tally or QuickBooks, run well on Make, Zapier or n8n with some custom logic. Complex ones, with legacy systems, high volumes or unusual business rules, need custom middleware in Node.js or Python, with queues, error handling and monitoring.

Tools we connect regularly: Salesforce, HubSpot, Zoho, Xero, Tally, QuickBooks, SAP Business One, Shopify, WooCommerce, Magento, WhatsApp Business API, Twilio, Google Workspace, Microsoft 365, Shiprocket and Delhivery.

Every integration includes monitoring. You can see whether data is flowing, you get an alert when something fails, and the logs show why.
''',
 includes=['Mapping of your current tools and dependencies', 'API-to-API integrations', 'Middleware and ETL pipelines', 'Make, Zapier and n8n workflows', 'Legacy system integration (database level or UI automation)', 'Data transformation and field mapping', 'Two-way sync with conflict rules', 'Monitoring and failure alerts'],
 related=['api-development-integration', 'business-automation', 'crm-erp-solutions', 'custom-software-development'],
),
dict(
 slug='payment-gateway-integration', cat='Software Development', icon='ph-credit-card',
 name='Payment Gateway Integration',
 title='Payment Gateway Integration: Stripe, Razorpay, PayPal | QivaLabs',
 desc='Payment gateway integration with Stripe, PayPal, Square, Razorpay, PayU, Cashfree and UPI: subscriptions, refunds, split payments and reconciliation.',
 h1='Payment Gateway Integration Services',
 tagline='Take payments in the right currencies and methods for where you sell.',
 card='Take payments in the right currencies and methods for where you sell.',
 keywords=['payment gateway integration', 'stripe integration developer', 'razorpay integration', 'subscription billing integration'],
 starts='one gateway integrated into your website or app, with webhooks and refunds',
 drivers='Subscriptions, split or marketplace payments, several gateways or currencies, and a reconciliation dashboard for your finance team.',
 body='''
A clumsy or unreliable checkout loses sales at the last step. The wrong gateway, or a careless setup, can also expose you to security and compliance problems.

The right setup depends on what you sell. An online store, a SaaS company billing subscriptions and an NBFC collecting EMIs all need different things. For US, UK, European and Australian businesses we integrate Stripe, PayPal and Square. For Indian businesses we use Razorpay, PayU, Cashfree and CCAvenue, and as a registered Razorpay reseller partner we can set up your account too.

Depending on your model, a proper integration handles:

- UPI, cards, net banking, wallets and EMI
- Subscriptions and recurring billing
- Payment links for invoices
- Webhooks that confirm payments that complete later
- Refunds and disputes
- Partial and split payments for marketplaces
- Multiple currencies

We follow PCI-DSS guidelines. Card details never touch your servers, because we use tokenisation and hosted payment pages, and we switch on the gateway's fraud checks. Your finance team gets a dashboard with transaction history, success and failure rates, and reconciliation exports that match your accounting software.
''',
 includes=['Gateway selection and account setup help', 'Stripe, Razorpay, PayU or Cashfree integration', 'UPI, card, net banking and wallet payments', 'Subscriptions and recurring billing', 'Webhooks for payment events', 'Refund and dispute flows', 'Payment dashboard and reconciliation exports', 'PCI-DSS compliance guidance'],
 related=['ecommerce-solutions', 'custom-software-development', 'loan-origination-software', 'api-development-integration'],
),
dict(
 slug='quality-assurance-testing', cat='Software Development', icon='ph-check-circle',
 name='QA and Testing',
 title='Software Testing & QA Services | QivaLabs',
 desc='Manual, automated and load testing with Playwright, Cypress, Postman, k6 and JMeter, plus a test plan that targets your riskiest user flows.',
 h1='Quality Assurance and Testing Services',
 tagline='Testing that catches bugs before your users do.',
 card='Testing that catches bugs before your users do.',
 keywords=['software testing services', 'qa testing company', 'test automation services', 'app testing services'],
 starts='a test plan and one full round of manual testing for a web or mobile app',
 drivers='The size of the app, automated test suites, devices and browsers covered, load testing, and how often you release.',
 body='''
A bug in production costs you trust and support time. In payments, data or operations, it can cost a lot more. Many teams test too late, too casually and without a plan.

The cheapest bug to fix is one caught while reviewing requirements, before any code exists. The most expensive is one a customer finds. So testing runs through the whole project for us, from the first spec to every release.

We start with a test plan. We read the requirements, pick out the user flows that matter most, list the edge cases and failure scenarios, and agree what counts as done. That puts the effort where the risk is.

Smaller projects usually need structured manual testing: written test cases, functional and regression checks, cross-browser and cross-device testing, and exploratory testing to find what the scripts miss.

Larger products get automated tests that run on every commit: unit tests, integration tests for APIs and databases, and end-to-end tests in Playwright or Cypress. Developers find out within minutes if a change broke something. For apps that expect heavy or spiky traffic, we run load tests in k6 or Apache JMeter.
''',
 includes=['Test strategy and plan', 'Manual functional and regression testing', 'Test case writing and management', 'Automated test suites (Playwright, Cypress)', 'API testing (Postman and automated)', 'Performance and load testing (k6, JMeter)', 'Cross-browser and cross-device testing', 'Bug reporting, tracking and retesting'],
 related=['custom-software-development', 'devops-infrastructure', 'mobile-app-development', 'enterprise-web-applications'],
),
# ---------------------------------------------------------------- AI & Automation
dict(
 slug='ai-integrated-automation', cat='AI & Automation', icon='ph-robot',
 name='AI Agents and Chatbots',
 title='AI Agent & Chatbot Development Company | QivaLabs',
 desc='AI agents, chatbots and workflow automation built on Claude, GPT and open-source models, for websites, WhatsApp and internal tools. Start with a pilot.',
 h1='AI Agent and Chatbot Development',
 tagline='AI that runs inside your real workflows, connected to your own software and data.',
 card='AI agents and chatbots connected to your own software and data.',
 keywords=['ai agent development company', 'ai chatbot development', 'agentic ai development', 'ai automation agency', 'ai chatbot cost', 'whatsapp ai chatbot', 'rag chatbot'],
 starts='a pilot AI assistant on one process, answering from your own data and running on real traffic',
 drivers='How many tools the agent connects to, how messy your documents and data are, the rules for what it may do alone, channels (website, WhatsApp, voice) and monthly volume. Model usage is billed separately at cost.',
 body='''
Most AI pilots never reach production because nobody connected them to the way the business actually runs. We start by finding the one or two processes where AI will cut cost, save time or improve quality, and we build for those first.

The work we're asked for most:

- AI agents that take actions across your tools, such as qualifying leads into your CRM or turning emailed orders into ERP entries
- Chatbots on your website or WhatsApp that answer from your own catalogue, policies and past tickets
- Reading invoices, contracts and application forms, and pulling the data into your systems
- Sorting incoming support requests and drafting replies for your team to check
- Answering staff questions from your internal documents

We build on Claude (Anthropic), GPT (OpenAI) and open-source models. The model is the easy part. Most of our time goes on the code around it: prompts, checks on the output, fallbacks when the model gets it wrong, cost tracking, and connections to your databases, APIs and screens.

If your data is sensitive, we can keep it under your control with self-hosted models or Azure OpenAI with data residency. For multi-step jobs, agents take a sequence of actions on their own and hand off to a person when they're unsure.

Every project starts with a short paid pilot on one process with a clear number attached. Read [what AI agents really cost in 2026](/blog/ai-agent-development-cost-small-business) and [AI chatbots for small businesses](/blog/ai-chatbot-development-small-businesses-india).
''',
 includes=['AI opportunity assessment and ROI mapping', 'LLM integration (Claude, GPT, open-source models)', 'Website and WhatsApp AI chatbots', 'AI agents with tool use and human hand-off', 'Document processing with OCR and AI extraction', 'AI classification and routing', 'Knowledge base (RAG) on your own documents', 'AI cost monitoring and output checks'],
 faq=[('What is the difference between a chatbot and an AI agent?', 'A chatbot answers questions. An AI agent takes actions: it can read an email, check your CRM, draft a quote or update a ticket, and it hands off to a person when it is unsure.'), ('Which AI models do you use?', 'We build on Claude (Anthropic), GPT (OpenAI) and open-source models. If your data is sensitive, we can use self-hosted models or Azure OpenAI with data residency.')],
 related=['business-automation', 'business-process-automation', 'custom-software-development', 'crm-erp-solutions'],
),
dict(
 slug='business-automation', cat='AI & Automation', icon='ph-whatsapp-logo',
 name='Business Automation and WhatsApp Bots',
 title='Business Automation, n8n & WhatsApp Bot Development | QivaLabs',
 desc='Business automation with n8n, Make, Zapier, custom scripts and the WhatsApp Business API: order bots, reminders, reports and CRM sync.',
 h1='Business Automation and WhatsApp Bots',
 tagline='Hand repetitive tasks like data entry, reminders and reports to software.',
 card='Hand repetitive tasks like data entry, reminders and reports to software.',
 keywords=['business automation services', 'whatsapp business api', 'whatsapp chatbot development', 'n8n automation agency', 'zapier expert', 'workflow automation'],
 starts='one automated workflow, such as WhatsApp order confirmations or payment reminders',
 drivers='The number of workflows, the WhatsApp Business API and its message fees, old software with no API, and the reports you want sent.',
 body='''
If your team spends hours a day on data entry, reports, follow-up emails and approvals, you're paying people for work software can do faster and without typos.

We start by finding the tasks that take the most time for the least value. The usual ones are invoice processing, sales follow-ups, stock reorder alerts, building and sending reports, onboarding paperwork for new staff and routing documents for approval.

Then we pick the tool that will be easiest to keep running for that task. That might be n8n, Make or Zapier, a Python or Node.js script for complex logic, webhooks, or RPA for old software with no API. Where you have a mix of old and new systems, we build a small middleware layer between them.

For businesses whose customers live on WhatsApp, we build bots on the WhatsApp Business API. One example is the [QIVA Bot for mandi traders](/blog/whatsapp-business-api-automation-wholesale-mandi): three bots on one backend that take customer orders, collect supplier stock updates and send the owner the day's numbers.

Every automation we build reports its own failures. If a job stops, your team hears about it before it causes problems further down the line.
''',
 includes=['Process audit and automation map', 'WhatsApp Business API bots', 'Workflow automation (n8n, Make, Zapier, custom)', 'RPA for software with no API', 'Automated reports and dashboards', 'Email and notification automation', 'Approval workflows', 'Monitoring and failure alerts'],
 related=['ai-integrated-automation', 'business-process-automation', 'api-development-integration', 'crm-erp-solutions'],
),
dict(
 slug='business-process-automation', cat='AI & Automation', icon='ph-clock-countdown',
 name='Business Process Automation',
 title='Business Process Automation (BPA) Services | QivaLabs',
 desc='Business process automation for procurement, HR, finance and operations: order to cash, procure to pay and hire to retire, with a full audit trail.',
 h1='Business Process Automation (BPA) Services',
 tagline='Automate a whole process, such as order to invoice, from start to finish.',
 card='Automate a whole process, such as order to invoice, from start to finish.',
 keywords=['business process automation', 'bpa services', 'workflow automation company', 'order to cash automation'],
 starts='one end-to-end process mapped, automated and monitored, with approvals and an audit trail',
 drivers='The number of steps, systems and approvers, legacy systems, AI steps that need judgement, and the training your team needs.',
 body='''
Many businesses automate single steps and leave people to pass work between them. The delays and mistakes happen in those hand-offs, so that's where we focus.

We treat BPA as process design first and technology second. We write down how the process works today: every step, decision, system and person involved. Then we mark what can go, where work gets stuck and where things fail, and design the new flow before we build anything.

Processes we automate often:

1. **Procure to pay:** purchase request, approval, purchase order, vendor confirmation, goods receipt, payment.
2. **Hire to retire:** offer, onboarding checklist, system access, payroll setup.
3. **Order to cash:** order, fulfilment, shipping notice, invoice, payment reconciliation.
4. **Compliance:** audit request, evidence collection, review, sign-off, archive.

We build these with integration platforms, custom code, RPA for older systems and AI where a step needs judgement. People stay in the loop for exceptions and approvals. Every run leaves an audit trail, so managers can see where each case is and who touched it.
''',
 includes=['Documentation of the current process', 'Design of the new process', 'Workflow platform setup', 'Cross-system integration', 'Approval and escalation rules', 'Exception handling with human checkpoints', 'Process dashboards and KPIs', 'Team training and change support'],
 related=['business-automation', 'ai-integrated-automation', 'api-development-integration', 'crm-erp-solutions'],
),
# ---------------------------------------------------------------- IT Infrastructure
dict(
 slug='cloud-solutions-migration', cat='IT Infrastructure', icon='ph-cloud',
 name='Cloud Migration',
 title='Cloud Migration Services: AWS, Azure, Google Cloud | QivaLabs',
 desc='Cloud migration and setup on AWS, Azure and Google Cloud, hosted in your region (US, UK, EU, Sydney, UAE or Mumbai) with backups and cost alerts.',
 h1='Cloud Migration Services: AWS, Azure and Google Cloud',
 tagline='Move to the cloud with a plan, and keep your business running while you do.',
 card='Move to the cloud with a plan, and keep your business running while you do.',
 keywords=['cloud migration services', 'aws migration', 'azure migration', 'cloud consulting', 'cloud migration cost'],
 starts='moving one application and its database to AWS, Azure or Google Cloud, with backups and cost alerts',
 drivers='The number of applications and databases, downtime limits, containerisation, compliance and whether you want us to manage the cloud afterwards. Cloud provider bills are separate.',
 body='''
Servers in a back room are hard to scale, fail with no backup and cost money every time the hardware ages. AWS, Google Cloud and Azure give you auto-scaling, a global CDN, managed databases and serverless computing at a price no in-house setup can match.

We start with a readiness check. We list what you run today, how the applications depend on each other, where the data flows and what security you need. Then we give you an estimate of the cost and timeline.

Next we design the target setup: which services, which region and which configuration for each workload. We define it in code with Terraform or AWS CloudFormation, so it can be rebuilt the same way every time.

The move happens in phases. We start with systems that aren't critical, to test the process, before we touch production. Each system runs in the old and new environments side by side until we've checked it, and only then do we switch over. Every step has a rollback plan.

After the move, we set cost alerts so the bill doesn't surprise you, configure auto-scaling and backups, plan for disaster recovery and resize resources to match real usage. If you'd rather not manage the cloud yourself, we can run it for you.
''',
 includes=['Readiness assessment and cost model', 'Cloud architecture (AWS, GCP or Azure)', 'Infrastructure as code (Terraform)', 'Database migration and tuning', 'Containerisation (Docker, Kubernetes)', 'Phased migration with rollback plans', 'Cost monitoring and right-sizing', 'Backups and disaster recovery'],
 related=['devops-infrastructure', 'enterprise-web-applications', 'database-design-management', 'cybersecurity-solutions'],
),
dict(
 slug='devops-infrastructure', cat='IT Infrastructure', icon='ph-git-branch',
 name='DevOps and Infrastructure',
 title='DevOps Services: CI/CD, Docker, Kubernetes, Terraform | QivaLabs',
 desc='CI/CD pipelines, Docker, Kubernetes, Terraform and Linux server setup, plus logging and monitoring with Prometheus, Grafana and Sentry.',
 h1='DevOps and Infrastructure Services',
 tagline='Faster releases and servers that add capacity when traffic grows.',
 card='Faster releases and servers that add capacity when traffic grows.',
 keywords=['devops services', 'devops consulting', 'ci cd pipeline setup', 'kubernetes consulting', 'terraform consulting'],
 starts='a CI/CD pipeline with Docker for one application, deploying to staging and production',
 drivers='The number of services and environments, Kubernetes, infrastructure as code for everything, and monitoring depth.',
 body='''
Manual deployments are slow and risky, and they hold everyone up. Without automated pipelines and monitoring, developers spend their time on operations instead of features. We set up three things.

**Pipelines.** With GitHub Actions, GitLab CI or Bitbucket Pipelines, every code push runs the tests, builds the container, pushes the image and deploys. Code moves from development to staging to production, with a check at each step.

**Infrastructure as code.** We define servers, databases, load balancers and networks in Terraform, so your setup is version-controlled, repeatable and auditable. We work on AWS, GCP, Azure and your own Linux servers. Docker gives every environment the same setup, and Kubernetes runs it, either on a managed service (EKS, GKE) or on bare metal, depending on your size and budget.

**Visibility.** Central logs in ELK or Loki, metrics in Prometheus and Grafana, and error tracking in Sentry show your team what's happening in production and help them respond fast when something breaks.
''',
 includes=['CI/CD pipelines (GitHub Actions, GitLab CI)', 'Docker containers and image registry', 'Kubernetes setup and management', 'Infrastructure as code (Terraform)', 'Linux server setup and hardening', 'Monitoring and alerts (Prometheus, Grafana)', 'Central logging (ELK, Loki)', 'Automated backups and disaster recovery'],
 related=['cloud-solutions-migration', 'enterprise-web-applications', 'cybersecurity-solutions', 'quality-assurance-testing'],
),
dict(
 slug='cybersecurity-solutions', cat='IT Infrastructure', icon='ph-shield-check',
 name='Cyber Security',
 title='Cyber Security Services for Small Businesses | QivaLabs',
 desc='Security audits, vulnerability scans, penetration tests and hardening for small and mid-sized businesses, including apps built with AI coding tools.',
 h1='Cyber Security Services for Small and Mid-sized Businesses',
 tagline='Find the gaps in your systems before attackers do.',
 card='Find the gaps in your systems before attackers do.',
 keywords=['cyber security services', 'penetration testing services', 'vulnerability assessment', 'security audit small business', 'vibe coded app security'],
 starts='a vulnerability scan and security review of one web app, with a prioritised fix list',
 drivers='The number of apps and servers, a full penetration test, fixing the findings, and compliance paperwork such as GDPR, PCI-DSS or DPDP.',
 body='''
Attackers target smaller businesses because they're easier to break into. Many assume they're too small to be a target and leave their defences weak. A breach can mean stolen money, ransomware, days of downtime, lost customer trust and fines if personal data leaks.

We don't sell fear. We find the risks most likely to hurt your business and fix those first, on a budget that suits your size.

We start by understanding your setup: web apps, APIs, internal networks, cloud accounts and how your staff work. We list what most needs protecting, such as customer data, financial records, intellectual property and operational systems, and check what currently protects it.

Next come vulnerability scans and, where it makes sense, penetration tests, in which we attack your systems the way a real attacker would. Then we fix what we found: patching, correcting misconfigurations, moving secrets into proper storage, a web application firewall and security headers, multi-factor authentication and secure coding rules for your developers.

If your app was built with AI coding tools, our own product Hakscan scans it for the security holes those tools tend to leave. If you need to meet GDPR, UK GDPR, PCI-DSS, Australia's Privacy Act, the UAE PDPL or India's DPDP Act, we help you put the controls and paperwork in place.
''',
 includes=['Security assessment and risk audit', 'Vulnerability scanning and penetration testing', 'Web application security (OWASP Top 10)', 'Security review for AI-built apps', 'Infrastructure hardening and configuration review', 'Multi-factor authentication and access review', 'Incident response planning', 'GDPR, PCI-DSS and DPDP compliance guidance'],
 related=['cloud-solutions-migration', 'devops-infrastructure', 'enterprise-web-applications', 'it-consulting'],
),
dict(
 slug='data-analytics-bi', cat='IT Infrastructure', icon='ph-chart-line-up',
 name='Data Analytics and BI',
 title='Data Analytics & BI Dashboard Services | QivaLabs',
 desc='Dashboards, data pipelines and automated reports in Metabase, Looker Studio or Power BI, built from your CRM, ERP, store and spreadsheets.',
 h1='Data Analytics and Business Intelligence Services',
 tagline="Dashboards that show what's working, built from the data you already have.",
 card="Dashboards that show what's working, built from the data you already have.",
 keywords=['bi dashboard development', 'data analytics services', 'power bi consultant', 'metabase setup', 'looker studio dashboard'],
 starts='one dashboard connected to up to three data sources, with automated refresh',
 drivers='The number of data sources and dashboards, a data warehouse, data cleaning, and custom React dashboards.',
 body='''
In most businesses the data exists but sits in spreadsheets, separate databases and reports someone builds by hand. By the time the boss sees a number it's out of date, and two teams disagree on which number is right.

We build the whole chain. Pipelines collect data from your sources and clean it. A warehouse in PostgreSQL or BigQuery stores it so it can be queried. Dashboards show each team the numbers it needs.

For most small and mid-sized businesses we recommend Metabase or Looker Studio, because they're affordable and easy to use. We also build in Power BI, or custom React dashboards when you need something specific.

Pipelines run on Python scripts, or on Airbyte or Fivetran when there are many sources. We pull from databases, SaaS tools such as Zoho, HubSpot and Shopify, spreadsheets and flat files.

The numbers clients track most are sales by product, region and rep; customer acquisition and retention; operational efficiency; margin, cash flow and receivables; and which marketing brings in customers. Every project ends with training, so your team can read the dashboards correctly and build new reports themselves.
''',
 includes=['KPI and requirements workshop', 'Data source audit and integration plan', 'ETL pipelines (Python, Airbyte, Fivetran)', 'Data warehouse (PostgreSQL, BigQuery)', 'Dashboards (Metabase, Looker Studio, Power BI)', 'Automated reports sent on schedule', 'Data quality checks and anomaly alerts', 'Team training and dashboard documentation'],
 related=['custom-software-development', 'business-process-automation', 'crm-erp-solutions', 'it-consulting'],
),
dict(
 slug='database-design-management', cat='IT Infrastructure', icon='ph-table',
 name='Database Design and Management',
 title='Database Design & Management: PostgreSQL, MySQL | QivaLabs',
 desc='Database design, tuning and management on PostgreSQL, MySQL, MongoDB and Redis, plus managed cloud databases on RDS, Cloud SQL and Atlas.',
 h1='Database Design and Management Services',
 tagline='Get the data structure right now and avoid a painful rebuild later.',
 card='Get the data structure right now and avoid a painful rebuild later.',
 keywords=['database design services', 'postgresql consultant', 'database performance tuning', 'mysql optimization'],
 starts='a schema design for a new app, or a performance audit of one existing database',
 drivers='Database size, replication and high availability, migrations between engines, and ongoing management.',
 body='''
A badly designed database works fine with a few thousand rows. Problems show up as the data grows: slow queries, records that don't match and a structure that can't take new features. By then, fixing it in a live system is expensive.

For new projects, we design the data model from the start: normalisation, relationships, indexes and naming rules that keep future work simple. We write down the schema and why we made each major choice.

For existing apps that have slowed down, we audit the database. We read the slow-query logs, check the indexes, look for N+1 query patterns in the application code, and recommend structural changes or rewritten queries.

Which database we use:

- **PostgreSQL:** our default for most applications.
- **MySQL or MariaDB:** for existing MySQL apps and WordPress sites.
- **MongoDB:** for document data and write-heavy workloads.
- **Redis:** for caching, sessions and real-time features.

Ongoing management covers backups that we test by restoring them, replication for read scaling and failover, scheduled maintenance, slow-query monitoring and capacity planning, including managed databases on AWS RDS, Cloud SQL and MongoDB Atlas.
''',
 includes=['Schema design and normalisation', 'PostgreSQL, MySQL or MongoDB setup', 'Indexing and query tuning', 'Performance audit and slow-query analysis', 'Replication and high availability', 'Backup, restore and disaster recovery', 'Managed cloud databases (RDS, Cloud SQL, Atlas)', 'Monitoring and capacity planning'],
 related=['custom-software-development', 'cloud-solutions-migration', 'devops-infrastructure', 'enterprise-web-applications'],
),
dict(
 slug='hosting-domain-management', cat='IT Infrastructure', icon='ph-cloud-check',
 name='Hosting and Domains',
 title='Managed Hosting & Domain Management Services | QivaLabs',
 desc='Managed hosting on Vercel, Netlify, Kinsta or a VPS, plus domains, DNS, SSL and email records. You own every account, with no lock-in.',
 h1='Hosting and Domain Management Services',
 tagline='Hosting set up properly and watched, so your site stays up.',
 card='Hosting set up properly and watched, so your site stays up.',
 keywords=['managed hosting services', 'website hosting management', 'domain management', 'vps management'],
 starts="managing one site's hosting, domain, SSL, email records and backups; the hosting provider's own fee is separate",
 drivers='The number of sites, a VPS you want us to run, traffic, and how fast you need us to respond.',
 body='''
Cheap shared hosting is fine until other sites on the same server slow yours down, it goes offline with no explanation, or something breaks at midnight and nobody answers.

We choose hosting to fit the site:

- **Static and JAMstack sites:** Vercel or Netlify.
- **Next.js apps:** Vercel, because it's built for the framework.
- **WordPress:** managed hosts like Kinsta or WP Engine, or cPanel shared hosting for simple sites.
- **Custom apps that need full control:** a VPS on DigitalOcean, Hetzner or AWS Lightsail, which we set up and manage.

On the domain side, we register domains with reputable registrars and set up DNS: A and CNAME records, MX records for email, and SPF, DKIM and DMARC so your emails don't land in spam. We install SSL certificates with auto-renewal and lock the domain against hijacking.

On servers we manage, we harden the operating system, configure the firewall, apply security updates automatically, rotate logs, check backups and watch disk, CPU and memory, with alerts when anything runs high. We document the whole setup, and every domain and hosting account is in your name.
''',
 includes=['Hosting selection and setup (Vercel, VPS, cPanel)', 'Domain registration and DNS', 'SSL certificates with auto-renewal', 'Email records (MX, SPF, DKIM, DMARC)', 'Server hardening and firewall', 'Uptime monitoring and alerts', 'Automated backups with restore tests', 'Performance and capacity alerts'],
 related=['website-design-development', 'devops-infrastructure', 'seo-performance-optimization', 'maintenance-amc'],
),
# ---------------------------------------------------------------- Support & Consulting
dict(
 slug='maintenance-amc', cat='Support & Consulting', icon='ph-lifebuoy',
 name='Maintenance and AMC',
 title='Website & App Maintenance Plans (AMC) | QivaLabs',
 desc='Maintenance plans for websites, apps and software: monthly updates, backups, security patches, monitoring and small changes from the team that knows your code.',
 h1='Website and Software Maintenance and AMC',
 tagline='A plan that keeps your site and software patched, backed up and current.',
 card='A plan that keeps your site and software patched, backed up and current.',
 keywords=['website maintenance services', 'website maintenance cost', 'app maintenance services', 'annual maintenance contract software'],
 starts='monthly updates, backups, monitoring and small fixes for one brochure website',
 drivers='What we look after (a brochure site, an online store or a custom app), the monthly hours of changes included, and response times.',
 body='''
Software is never finished. Libraries release security patches, browser updates break layouts, tables grow until queries slow down, content goes out of date and forms stop working without anyone noticing. Left alone, even a well-built system slowly gets worse.

An annual maintenance contract (AMC) means we look after it on a schedule. A typical plan includes:

- Monthly updates to frameworks, libraries and plugins to close security holes
- Monitoring with alerts for downtime, errors and slowdowns
- Regular security scans and certificate renewals
- Database maintenance and tuning
- Content updates and small features, up to a set number of hours a month
- A written health check every quarter
- Priority response when something critical breaks

We also keep a register of everything we look after: hosting accounts, domains, SSL certificates and their expiry dates, and software versions. That register belongs to you, so if you ever switch providers you won't lose track of anything.

Regular maintenance costs far less than emergency fixes, and much less than a breach or data loss caused by a patch nobody applied.
''',
 includes=['Monthly dependency and security updates', 'Uptime and performance monitoring', 'SSL certificate renewal', 'Database backups and integrity checks', 'Bug fixes and small content changes (monthly hours included)', 'Quarterly health check report', 'Priority response SLA for critical issues', 'Asset register and documentation'],
 related=['hosting-domain-management', 'website-design-development', '24-7-technical-support', 'dedicated-account-management'],
),
dict(
 slug='24-7-technical-support', cat='Support & Consulting', icon='ph-phone',
 name='24/7 Technical Support',
 title='24/7 Technical Support & Monitoring Services | QivaLabs',
 desc='24/7 technical support with monitoring, on-call engineers on WhatsApp or phone, and P1/P2/P3 response times, for businesses in five regions.',
 h1='24/7 Technical Support Services',
 tagline='Someone picks up, day or night, when a system you rely on goes down.',
 card='Someone picks up, day or night, when a system you rely on goes down.',
 keywords=['24/7 technical support', 'it support services', 'website monitoring service', 'on-call support'],
 starts='round-the-clock monitoring and on-call cover for one system, with a P1 response SLA',
 drivers='The number of systems covered, response time targets, systems built by other vendors, and monthly reporting.',
 body='''
An online store that takes orders overnight, a booking platform with guests in other time zones, a field app used on night shifts: if any of these goes down at 3 a.m., it costs you the same as at 3 p.m. Our 24/7 support has three parts.

**Monitoring that never stops.** We run uptime checks from several locations, application health checks, error-rate tracking from your logs, database connection and query-time checks, SSL expiry alerts and server metrics. When something crosses a threshold, the on-call engineer is alerted straight away.

**A written incident procedure.** Every incident is graded P1, P2 or P3 by its impact on your business. Each grade has a target response time, a target fix time and a named escalation path. After every incident you get a report covering the root cause, the fix and what we changed to stop it happening again.

**A person to talk to.** Outside office hours you reach an on-call engineer on WhatsApp or by phone, with response times set by the SLA in your contract.

We offer 24/7 support for systems we built. We can also cover systems built by other vendors once we've learned them properly.
''',
 includes=['Always-on uptime and health monitoring', 'Automatic alerts on every critical metric', 'Written incident procedure with P1/P2/P3 SLAs', 'On-call engineer on WhatsApp or phone', 'Root-cause report after each incident', 'Monthly incident summary and trends', 'Preventive maintenance', 'Escalation to senior engineers for P1 incidents'],
 related=['maintenance-amc', 'dedicated-account-management', 'hosting-domain-management', 'devops-infrastructure'],
),
dict(
 slug='dedicated-account-management', cat='Support & Consulting', icon='ph-handshake',
 name='Dedicated Account Manager',
 title='Dedicated Account Manager for Your Projects | QivaLabs',
 desc='A named account manager for all your QivaLabs work: one contact for requests, weekly updates, monthly reviews and early warnings on risks.',
 h1='Dedicated Account Management',
 tagline='One named person who knows your project and keeps you updated.',
 card='One named person who knows your project and keeps you updated.',
 keywords=['dedicated account manager', 'technology partner', 'outsourced project management'],
 starts='a named account manager, a weekly status update and a monthly review meeting',
 drivers='How many projects and teams are involved and how often you want updates and meetings.',
 body='''
One developer on one project is easy to manage. Ongoing maintenance, active development, some consulting and new projects in planning, all handled by different specialists, is not. Keeping track of it becomes a job in itself.

Your account manager is one person who knows your goals, your history, your preferences and every system we run for you.

Day to day, they take your requests, agree priorities, follow the specialists' work and report back as often as you like, in the format you like. You never have to write a technical spec for a change; your account manager does that.

They also warn you before things go wrong: a domain about to expire, a library that needs updating, a page that's getting slower each month. When you're weighing up something new, they help you think it through before you commit.

Once a month you meet to review what was delivered, look at what's coming and check the work still matches where your business is heading. Account management is available on its own or as part of a wider retainer.
''',
 includes=['Named account manager for all QivaLabs work', 'One contact for requests and escalations', 'Weekly status update by email or call', 'Delivery coordination across specialist teams', 'Monthly account review meeting', 'Early warning on risks', 'Help writing briefs and scoping', 'Input on your technology roadmap'],
 related=['maintenance-amc', 'it-consulting', 'customer-support-services', '24-7-technical-support'],
),
dict(
 slug='it-consulting', cat='Support & Consulting', icon='ph-chat-circle-dots',
 name='IT Consulting',
 title='IT Consulting Services: Strategy & Architecture | QivaLabs',
 desc='Independent IT consulting: technology strategy, architecture reviews, vendor selection and fractional CTO advice for startups and SMEs.',
 h1='IT Consulting Services',
 tagline='Independent advice before you spend money on a platform, vendor or rebuild.',
 card='Independent advice before you spend money on a platform, vendor or rebuild.',
 keywords=['it consulting services', 'fractional cto', 'technology consulting', 'software architecture review'],
 starts='a technology or architecture review with a written report and recommendations',
 drivers='The size of your systems, a full digital transformation roadmap, running an RFP, and ongoing fractional CTO time.',
 body='''
Most failed technology projects went wrong at the start: the wrong platform, the wrong vendor, an architecture that couldn't grow or a scope nobody pinned down. Good execution can't save a bad early decision.

Every vendor will tell you their product is the answer. You need advice from someone who isn't paid to sell you one. Our consulting covers three questions:

1. **Strategy:** what should we build, buy or automate?
2. **Architecture:** will our current systems cope with where we're going?
3. **Selection:** which tool or partner fits this requirement?

If you're moving from paper or scattered tools to connected systems, we build the roadmap: which projects to do first based on impact and effort, in what order, and the business case for each.

If you already have systems, we review the architecture. We check whether your current choices will hold up, list the technical debt, and recommend how to make things easier to maintain and scale. These reviews usually turn up some quick wins as well as longer-term fixes.

For vendor selection, we set the evaluation criteria, run the RFP, score responses against your needs, check references and oversee proofs of concept. Our consultants build and maintain the same kinds of systems they advise on.
''',
 includes=['Digital transformation strategy and roadmap', 'Architecture review and recommendations', 'Technology stack assessment', 'Vendor selection and RFP management', 'Platform evaluation and proof-of-concept oversight', 'IT budget planning and cost reduction', 'IT governance and policies', 'Fractional CTO advice for startups and SMEs'],
 related=['cloud-solutions-migration', 'cybersecurity-solutions', 'custom-software-development', 'devops-infrastructure'],
),
dict(
 slug='technical-documentation-training', cat='Support & Consulting', icon='ph-file-text',
 name='Documentation and Training',
 title='Technical Documentation & Training Services | QivaLabs',
 desc='API docs, developer handover notes, user manuals, SOPs, video walkthroughs and team training for your software, delivered in formats you can edit.',
 h1='Technical Documentation and Training Services',
 tagline='Write down how your systems work so your team can run them without us.',
 card='Write down how your systems work so your team can run them without us.',
 keywords=['technical documentation services', 'api documentation', 'software training', 'sop writing'],
 starts='a user manual or admin guide for one system, plus one training session',
 drivers='The number of systems and audiences, API documentation, video walkthroughs and how many training sessions you need.',
 body='''
If only two people know how a system works, you have a problem the day one of them is on leave or quits. Missing documentation is one of the main reasons custom software becomes expensive to maintain and hard to hand over.

For technical teams, we write API documentation to the OpenAPI standard, admin guides for the people who configure and maintain the system, developer handover notes when code moves to an in-house team or a new vendor, and architecture decision records that explain why key choices were made.

For everyone else, we write user manuals and how-to guides in plain language, standard operating procedures (SOPs) for processes that run on your software, video walkthroughs of complicated workflows, and knowledge base articles for an internal wiki or a customer help centre.

Training is built around your team. That might be hands-on sessions on the workflows people use every day, train-the-trainer sessions so you can teach new staff yourselves, or onboarding for new hires on custom systems. Sessions run online or in person.

Everything is delivered in formats you can keep updating, such as Word, Notion or Confluence, rather than PDFs that go out of date.
''',
 includes=['API documentation (OpenAPI/Swagger)', 'Architecture and developer handover docs', 'User manuals and how-to guides', 'Standard operating procedures (SOPs)', 'Video walkthroughs', 'Internal wiki content', 'Admin and operations guides', 'Team training (online or in person)'],
 related=['custom-software-development', 'it-consulting', 'maintenance-amc', 'dedicated-account-management'],
),
dict(
 slug='customer-support-services', cat='Support & Consulting', icon='ph-chats-circle',
 name='Customer Support Setup',
 title='Customer Support Setup: Helpdesk, Live Chat & WhatsApp | QivaLabs',
 desc='Set up customer support across chat, email, phone and WhatsApp: Freshdesk, Zoho Desk or Zendesk, SLAs, escalation rules and agent training.',
 h1='Customer Support Services and Infrastructure',
 tagline='Set up a support desk that answers quickly and keeps customers coming back.',
 card='Set up a support desk that answers quickly and keeps customers coming back.',
 keywords=['helpdesk setup', 'freshdesk implementation', 'zendesk setup', 'customer support software setup'],
 starts='a helpdesk on Freshdesk, Zoho Desk or Zendesk with ticket categories, SLA rules and reply templates',
 drivers='The number of channels (chat, email, phone, WhatsApp), chatbot flows, CRM integration and agent training.',
 body='''
Without a proper system, complaints get lost in WhatsApp threads, inboxes and phone calls. Answers vary by who picks up, fixes take days, and customers leave.

We don't run your support for you. We set up the tools, processes and training so your own team can run it well.

- **Chat:** live chat on Intercom, Freshchat or Tidio, with chatbot flows that answer common questions and pass the rest to a person.
- **Email:** a helpdesk on Freshdesk, Zoho Desk or Zendesk, with ticket categories, SLA rules, assignment logic and reply templates.
- **Phone and WhatsApp:** call routing, voicemail to email and the WhatsApp Business API for support conversations.

We also design the process around the tools: which issues go to which team, response times by severity, a knowledge base agents can search quickly, and a way to review and score conversations.

Finally, we connect the helpdesk to your CRM and product data, so agents see each customer's purchases, recent conversations and account status while they help.
''',
 includes=['Helpdesk setup (Freshdesk, Zoho Desk, Zendesk)', 'Live chat with chatbot flows', 'Email ticketing and SLA rules', 'WhatsApp Business API integration', 'Phone system and call routing', 'Knowledge base and FAQ structure', 'Support process and escalation design', 'Agent training and quality reviews'],
 related=['crm-erp-solutions', 'ai-integrated-automation', 'dedicated-account-management', '24-7-technical-support'],
),
]

# Specialist pages: a closer look at one part of a service above. They are not
# counted in the 31 services and take their price from `price_as`.
SPECIALIST = [
dict(
 slug='shopify-development', price_as='ecommerce-solutions', cat='Digital & Marketing', icon='ph-storefront',
 name='Shopify Development', noun='a Shopify store',
 title='Shopify Development Company for US & UK Stores | QivaLabs',
 desc='Shopify store design and development for US and UK brands, from $2,500. Send a short brief and get a fixed quote within 48 hours.',
 h1='Shopify development for US and UK stores',
 tagline='We design, build and launch Shopify stores as a registered Shopify Partner. You get a fixed price before work starts, and the store is yours.',
 card='Shopify stores designed, built and launched by a registered Shopify Partner.',
 keywords=['shopify development company', 'shopify store development', 'shopify developer', 'shopify store cost', 'hire shopify developer'],
 starts='a Shopify store on a premium theme, set up with your products, payments, shipping and taxes',
 drivers='A custom theme or headless build, the size of the catalogue, product options, integrations with your ERP or courier, multiple currencies and marketplace syncs.',
 body='''
Shopify development means setting up, designing and extending an online store on Shopify, from the theme and product pages to payments, shipping, tax and the apps behind it. We do that work for brands in the US, UK, Europe, Australia, the UAE and India.

## What does the starting price include?

You get a store on a premium theme, set up with your products, payments, shipping and taxes. That is enough for many brands to launch. A custom theme, a large catalogue or a link to your ERP adds to the price, and your quote lists each one.

Our price does not include fees you pay to others, such as your Shopify plan, paid apps and payment processing.

## Which Shopify build do you need?

| Build | Choose it when | What to know |
|---|---|---|
| Premium theme | You want to launch soon and your products are simple to show | Lowest cost, and easy for your team to edit |
| Custom theme | Your brand or product pages need a layout no theme gives you | More design and testing time |
| Headless storefront | You need a custom front end but want to keep Shopify's checkout and admin | Highest cost, and changes need a developer |

If a premium theme will do the job, we'll tell you.

For plan prices, app costs and a first-year budget, read [how much a Shopify store costs in 2026](/blog/shopify-store-cost-2026).

## Is Shopify better than WooCommerce?

Shopify is the simpler choice for most brands, because hosting, security updates and checkout are part of the subscription. WooCommerce runs on WordPress and gives you more control, but someone has to look after hosting, updates and plugins. We build on both, so we have no reason to push you to one.

## How do you set up a store for the US or UK?

For US stores we set up sales tax and payment methods such as cards, PayPal and Apple Pay. For UK stores we set up VAT and prices in pounds. If you sell in both, one store can show each shopper their own currency.

Most shoppers arrive on a phone, so we design mobile first. Product pages get clear photos, short specs and an obvious buy button. When you're ready to grow, we add email capture, abandoned-cart recovery, reviews and loyalty schemes.
''',
 includes=['Theme setup or custom theme design', 'Products, variants and collections', 'Payments, shipping and tax setup', 'Multi-currency checkout', 'App selection and integration', 'ERP, courier and marketplace links', 'Abandoned-cart recovery and email capture', 'Mobile testing and launch'],
 faq=[('Who owns the Shopify store?', 'You do. The store account, domain, theme code and content are in your name, and all code and IP we write are assigned to you.'),
      ('Is QivaLabs an official Shopify Partner?', 'Yes. QivaLabs LLP is a registered Shopify Partner, which lets us build, customise and launch stores for client businesses.')],
 related=['ecommerce-solutions', 'payment-gateway-integration', 'ui-ux-design', 'digital-marketing'],
),
]

BY_SLUG = {s['slug']: s for s in SERVICES + SPECIALIST}

# Shared FAQ answers on every service page (after the service's own cost question).
SHARED_FAQ = [
    ('How quickly can I get a quote?', 'Send a short brief and you get a written scope, a timeline and a fixed quote within 48 hours. There is no obligation.'),
    ('Do you support the work after it goes live?', 'Yes. We offer maintenance plans (AMC), 24/7 technical support and a named account manager, so the people who built it also look after it.'),
    ('Which countries do you work with, and who owns the code?', 'We work with businesses in the USA, UK, Australia, Europe, the UAE and India. Projects run fully online, we sign your NDA before the first detailed call, and all code and IP are assigned to you.'),
]
