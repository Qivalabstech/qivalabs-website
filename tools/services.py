"""Service catalogue: one entry per /services/<slug> page.

Copy follows the QivaLabs voice (plain, specific, no filler). Prices live in
pricing.py; `starts` says what the starting price buys and `drivers` says what
pushes it up, so every page can answer "how much does it cost?".

Body text is Markdown.
"""

CATEGORIES = ['Software Development', 'AI & Automation', 'Digital & Marketing', 'IT Infrastructure', 'Support & Consulting']

SERVICES = [
dict(
 slug='website-design-development',
 cat='Digital & Marketing',
 icon='ph-browser',
 name='Website Design and Development',
 title='Web Development Company for Business Websites | QivaLabs',
 desc='Website design and development from $1,500: fast, mobile-first sites on Next.js, WordPress or Webflow. You own the code. Get a fixed quote in 48 hours.',
 h1='Web Design and Development Company',
 tagline='We design and build business websites that load fast, read clearly on a phone and bring in enquiries.',
 card='We design and build business websites that load fast, read clearly on a phone and bring in enquiries.',
 keywords=['web development company', 'website design and development', 'website development company', 'business website design', 'website development cost'],
 starts='a 5-page business website: mobile-first design, contact form, basic SEO and hosting setup',
 drivers='The number of pages, custom design versus a refined template, copywriting, bookings or payments, a CMS your team edits, and a second language.',
 body='''
Web development is the work of designing, coding and launching a website. We do all of it: page structure, design, build, technical SEO and hosting. Our starting price covers a five-page business website with a contact form, and you get a fixed quote within 48 hours of sending a brief.

## What do you get in a business website?

First we ask who visits your site and what you'd like them to do there. The answers decide the pages, the order of the information and where the enquiry form sits.

You then see the design before we write any code. The finished site has clean headings, structured data and compressed images, so Google can read it and people on slow connections can use it.

Two sites to look at: a sixteen-page catalogue for [Wee Care Solutions](/portfolio/wee-care-solutions-kitchen-appliances) in Texas, and a product site for [Stashfin](/portfolio/stashfin-kitchen-appliances) in the US.

## Which platform should your website use?

| Platform | Good fit when | Who edits it |
|---|---|---|
| Next.js with a headless CMS | Speed matters, or the site will grow into an app | Your team, through the CMS |
| WordPress | Your team already knows it or you publish often | Your team |
| Webflow | Marketing wants to change layouts without a developer | Your marketing team |

We build on all three. We'll suggest one after we know who will update the site and how often.

## What happens after launch?

You own the code, the domain and the hosting account. If you'd like us to look after updates and backups, our [maintenance plans](/services/maintenance-amc) start small. You can also take the site to another developer, because nothing in it depends on us.
''',
 includes=['Custom mobile-first design', 'Build on Next.js, React, WordPress or Webflow', 'CMS for editing your own content', 'Landing and lead capture pages', 'Contact forms and lead routing', 'Technical SEO setup (meta tags, schema, sitemap)', 'Page speed work (Core Web Vitals)', 'Hosting and deployment (Vercel, Netlify, cPanel)'],
 faq=[
  ('Can I edit the website myself?', 'Yes. We build with a headless CMS, WordPress or Webflow, so you can change text, images and pages without a developer.'),
  ('Will my website show up on Google?', 'Google can find it from launch day, because we set up the sitemap, page titles, structured data and Search Console. Ranking for competitive searches takes longer and usually needs ongoing [SEO](/services/seo-performance-optimization).'),
  ('Can you redesign a website I already have?', "Yes. We check which pages already bring in traffic, keep or redirect their addresses, and rebuild the rest, so a redesign doesn't cost you the rankings you have."),
 ],
 related=['ecommerce-solutions', 'ui-ux-design', 'seo-performance-optimization', 'hosting-domain-management'],
),
dict(
 slug='ecommerce-solutions',
 cat='Digital & Marketing',
 icon='ph-shopping-cart',
 name='E-commerce Development',
 title='Ecommerce Website Development Company | QivaLabs',
 desc='Ecommerce website development on Shopify, WooCommerce or custom code, from $2,500. Payments, tax and shipping set up for your market. Shopify Partner.',
 h1='Ecommerce Website Development',
 tagline='Online stores set up for the country you sell in, with the right payments, tax and shipping from day one.',
 card='Online stores set up for the country you sell in, with the right payments, tax and shipping from day one.',
 keywords=['ecommerce website development', 'ecommerce development company', 'online store development', 'ecommerce website cost', 'woocommerce developer'],
 starts='a Shopify store on a premium theme, set up with your products, payments, shipping and taxes',
 drivers='A custom theme or headless build, the size of the catalogue, product options, integrations with your ERP or courier, multiple currencies and marketplace syncs.',
 body='''
Ecommerce development means building an online store and everything behind it: catalogue, checkout, tax, shipping and stock. We build on Shopify, WooCommerce or custom code. As a registered Shopify Partner we launch most stores on Shopify, because hosting and checkout security come with it.

## Shopify, WooCommerce or custom: which should you choose?

| Option | Choose it when | Watch out for |
|---|---|---|
| Shopify | You want to sell soon and leave hosting to someone else | Monthly plan and app fees |
| WooCommerce | You already run WordPress and want more control | Someone has to handle updates and hosting |
| Custom store | Your pricing, checkout or stock rules don't fit either | Highest build cost |

If you've settled on Shopify, go to our [Shopify development](/services/shopify-development) page. For the full bill, read [what a Shopify store costs in 2026](/blog/shopify-store-cost-2026).

## How do you set up payments, tax and shipping?

It depends on where you sell. For US, UK and European stores we connect Stripe, PayPal and Apple Pay, with sales tax or VAT. Indian stores get UPI, net banking, GST billing and cash on delivery, with Shiprocket or Delhivery for shipping.

## What does a good product page need?

Most shoppers arrive on a phone, so that's the version we design first. Each product page has clear photos, short specs, a buy button you can't miss, and your returns policy close to it.

Behind the store we set up orders, stock, discounts and customer accounts. Abandoned-cart emails, reviews and loyalty schemes can wait until you have traffic to use them on.
''',
 includes=['Mobile-first storefront design', 'Shopify, WooCommerce or headless build', 'Product catalogue and categories', 'Payments (Stripe, Razorpay, PayU, UPI)', 'GST, VAT and sales tax setup', 'Shipping integration (Shiprocket, Delhivery, custom)', 'Order and inventory management', 'Abandoned-cart recovery and email automation'],
 faq=[
  ('Can one store sell in several currencies?', 'Yes. We set up multi-currency checkout with the payment methods and VAT, GST or sales tax each market needs.'),
  ('Can you connect my store to my accounting software or ERP?', 'Yes. We link stores to tools such as QuickBooks, Xero, Tally and Zoho so orders and stock update without retyping. See [API integration](/services/api-development-integration).'),
  ('Who owns the store after launch?', 'You do. The store account, domain, theme and any code we write are in your name.'),
 ],
 related=['website-design-development', 'payment-gateway-integration', 'digital-marketing', 'custom-software-development'],
),
dict(
 slug='ui-ux-design',
 cat='Digital & Marketing',
 icon='ph-hand-tap',
 name='UI/UX Design',
 title='UI/UX Design Services for Apps and Websites | QivaLabs',
 desc='UI/UX design for apps, SaaS and websites: user research, wireframes, Figma prototypes and design systems your developers can build from. From $1,200.',
 h1='UI/UX Design Services',
 tagline='Research, wireframes and Figma designs for screens people understand the first time they see them.',
 card='Research, wireframes and Figma designs for screens people understand the first time they see them.',
 keywords=['ui ux design services', 'ui ux design agency', 'app design services', 'figma design agency', 'saas product design'],
 starts='wireframes and high-fidelity Figma designs for up to 10 screens',
 drivers='The number of screens, user research and testing rounds, a full design system, and mobile, tablet and desktop versions.',
 body='''
UI/UX design is the work of deciding what goes on each screen, how people move between screens and how it all looks. Our starting price covers wireframes and finished Figma designs for up to ten screens, ready for your developers or ours to build.

## How does the design process work?

For a new product, we interview the people who'll use it and look at what they use now. For an existing one, we watch people try to complete a task and note where they stop.

The structure comes next: what goes where, and what it's called. We test that with users before drawing anything detailed, since a mistake here shows up on every screen.

Then we design. Wireframes settle the layout, and the final Figma files show colours, type and spacing. They also cover the states that get forgotten, such as an empty list, a slow load or a failed payment.

## When is a clickable prototype worth it?

When the product is large or the idea is new. We link the Figma screens so people can tap through them like a real app. Changing a prototype takes hours. Changing a finished app takes weeks.

## Do you need a design system?

If several people will build screens over the next few years, yes. It's a shared library of buttons, forms and rules, so new screens match the old ones. A single small app can do without it.
''',
 includes=['User research and personas', 'Information architecture and user flows', 'Wireframes (low and mid fidelity)', 'High-fidelity UI design in Figma', 'Clickable prototypes for user testing', 'Design system and component library', 'Responsive design for mobile, tablet and desktop', 'Developer handoff with detailed specs'],
 faq=[
  ('Can our own developers build from your designs?', "Yes. You get the Figma files with specs, components and notes on every state, and we answer your developers' questions during handover."),
  ('Can you improve an app that already exists?', 'Yes. We start with a usability review of the live product, list the problems by how much they hurt, and redesign the worst screens first.'),
  ('Do you also build what you design?', 'We do, as a separate step. Many projects go from design to [mobile app](/services/mobile-app-development) or [web development](/services/website-design-development) with the same team.'),
 ],
 related=['website-design-development', 'mobile-app-development', 'branding-identity', 'saas-product-development'],
),
dict(
 slug='branding-identity',
 cat='Digital & Marketing',
 icon='ph-flag',
 name='Branding and Identity',
 title='Branding Services: Logo and Brand Identity | QivaLabs',
 desc='Logo design and brand identity from $800: logo versions, colours, typography, brand voice and a style guide for new businesses and rebrands.',
 h1='Branding and Logo Design Services',
 tagline='A logo, colours and tone of voice, written up in a guide your team and suppliers can follow.',
 card='A logo, colours and tone of voice, written up in a guide your team and suppliers can follow.',
 keywords=['branding services', 'logo design services', 'brand identity design', 'brand guidelines', 'rebranding services'],
 starts='a logo with secondary and icon versions, a colour palette, typography and a short style guide',
 drivers='Brand strategy workshops, naming, the number of logo concepts, stationery and social templates, and a full brand voice guide.',
 body='''
Brand identity is how a business looks and sounds everywhere a customer meets it. Our starting package gives you a logo with secondary and icon versions, a colour palette, typography and a short style guide.

## What do we decide before designing a logo?

We look at your market, your competitors and the customers you'd like more of. Then we agree on how you want to be seen, in a sentence or two. A logo drawn before that conversation is a guess.

## What's in the style guide?

It covers how to use the logo, which colours go together, which fonts to use at which size, and what to avoid. A printer or a new employee should be able to follow it without calling us.

If you need it, we also write down how the brand sounds. That covers emails, social posts and proposals, so a pitch deck and an Instagram caption read like the same company.

## Is it a new brand or a refresh?

New businesses need the full set. If customers already recognise you, a refresh is often better: we keep what they know and tidy up what has drifted. We'll tell you which one we'd pick after seeing what you use today.
''',
 includes=['Brand strategy and positioning workshop', 'Logo design (primary, secondary and icon versions)', 'Colour palette with usage rules', 'Typography selection and pairing', 'Brand style guide', 'Business card, letterhead and stationery', 'Social media profile and cover templates', 'Brand voice and tone guidelines'],
 faq=[
  ('Which logo files will I get?', 'Primary, secondary and icon versions in vector and web formats, in full colour and single colour, for print and screen.'),
  ('Can you update our website to match the new brand?', 'Yes. Once the guide is approved, we can apply it to your [website](/services/website-design-development), social profiles and templates.'),
  ('Do I own the logo?', 'Yes. All rights in the final designs are assigned to you.'),
 ],
 related=['digital-marketing', 'ui-ux-design', 'website-design-development', 'seo-performance-optimization'],
),
dict(
 slug='seo-performance-optimization',
 cat='Digital & Marketing',
 icon='ph-gauge',
 name='SEO and Site Speed',
 title='SEO Services: Technical SEO, AEO and GEO | QivaLabs',
 desc='Monthly SEO services from $400: technical SEO, Core Web Vitals, local SEO, and AEO and GEO work so Google, ChatGPT and Perplexity can read your site.',
 h1='SEO Services for Google and AI Search',
 tagline='Technical SEO, faster pages and clearer content, so people can find you on Google and in AI answers.',
 card='Technical SEO, faster pages and clearer content, so people can find you on Google and in AI answers.',
 keywords=['seo services', 'technical seo services', 'seo cost per month', 'answer engine optimization', 'generative engine optimization', 'local seo services'],
 starts='monthly technical SEO, on-page fixes, Google Business Profile upkeep and a report for one site',
 drivers='The size of the site, how competitive your keywords are, how many locations you serve, and how much new content you want each month.',
 body='''
SEO is the work of making your site easy for search engines to read and worth showing to people. Our monthly plan covers technical fixes, on-page work, Google Business Profile upkeep and a report for one site.

## What do we check first?

- What Google has indexed, compared with the pages you have
- Anything blocking it, such as robots.txt rules or stray noindex tags
- Duplicate pages, canonical tags and redirect chains
- Structured data errors, internal links and orphan pages
- Core Web Vitals: loading speed, layout shift and response to taps

You get a list in order of importance. Then we fix it, which is where many audits stop.

## What are AEO and GEO?

AEO, or answer engine optimization, is writing pages so a search engine can lift a direct answer from them. GEO, generative engine optimization, is the same idea for tools such as ChatGPT, Perplexity and Google's AI Overviews.

On your site, that means clear answers near the top, facts with sources, structured data and an llms.txt file. Off your site, reviews and directory listings matter too, because AI tools check what others say about you.

## How long does SEO take?

Technical fixes can show within weeks. Moving up for competitive searches usually takes months, and nobody can promise a position. Each month we report which searches improved, which didn't and what we'll do next.
''',
 includes=['Technical SEO audit with a prioritised fix list', 'Core Web Vitals and Lighthouse improvements', 'Structured data (JSON-LD) and llms.txt', 'Local SEO and Google Business Profile', 'Image and JavaScript optimisation', 'Internal linking and crawl structure', 'Google Search Console setup and error fixes', 'Monthly SEO report'],
 faq=[
  ('Can you guarantee first place on Google?', 'No, and be careful with anyone who does. We can fix what holds a site back, target searches you have a fair chance at, and show you the numbers each month.'),
  ('How do I get my business recommended by ChatGPT?', 'Make your site easy to quote, with plain answers, prices and proof. Then get mentioned elsewhere: reviews, directories and articles. We handle the site and give you a list for the rest.'),
  ('Do you do local SEO?', 'Yes. We set up and maintain your Google Business Profile, fix your name and address across listings, and build pages for the areas you serve.'),
 ],
 related=['digital-marketing', 'website-design-development', 'hosting-domain-management', 'branding-identity'],
),
dict(
 slug='digital-marketing',
 cat='Digital & Marketing',
 icon='ph-megaphone',
 name='Digital Marketing',
 title='Digital Marketing Agency: Google and Meta Ads | QivaLabs',
 desc='Google Ads, Meta Ads, SEO, content and email from $600 a month, measured by leads and sales. You own the ad accounts and pay ad spend directly.',
 h1='Digital Marketing Services',
 tagline='Google and Meta ads, content and email, judged by the leads and sales they bring in.',
 card='Google and Meta ads, content and email, judged by the leads and sales they bring in.',
 keywords=['digital marketing agency', 'google ads management', 'meta ads agency', 'ppc management services', 'performance marketing agency'],
 starts='management of one ad channel (Google or Meta) with tracking and a monthly report; ad spend is paid by you directly',
 drivers='The number of channels, ad spend under management, content and creative volume, and how many markets or languages you target.',
 body='''
Digital marketing brings people to your business through search, ads, social media and email. Our starting price covers one ad channel, Google or Meta, with conversion tracking and a monthly report. You pay the ad spend to Google or Meta yourself.

## Which channel should you start with?

Start with Google Ads if people already search for what you sell. Meta ads suit products people don't know to look for, or anything that sells on a picture. SEO costs less per lead over time but takes months to build, so we often run it beside ads.

QivaLabs is enrolled as an agency in Meta's partner program.

## How do you measure results?

Before any money is spent, we set up tracking for the action that matters to you, such as a form, a call or a purchase. The monthly report shows what each one cost and what we'll change. We leave likes and impressions out of it.

## What do you need to have ready?

A page worth sending people to. If the landing page is slow or unclear, ads only make that more expensive, so we check it first and [fix it](/services/website-design-development) if we have to.
''',
 includes=['SEO: technical, on-page and off-page', 'Google Ads (Search, Display, YouTube)', 'Meta Ads (Facebook and Instagram)', 'Content marketing and blog planning', 'Social media management (LinkedIn, Instagram, Facebook)', 'Local SEO and Google Business Profile', 'Email campaigns', 'Analytics setup, tracking and monthly reports'],
 faq=[
  ('How much should I spend on ads?', 'It depends on what a customer is worth to you and what clicks cost in your market. We estimate both before you commit, and start with a test budget.'),
  ('Who owns the ad accounts?', "You do. The accounts, audiences and data stay in your business's name, so you keep the history if we stop working together."),
  ('Do you create the ads too?', "Yes. We write the copy and design the images. If you have product photos or video, we'll use them."),
 ],
 related=['seo-performance-optimization', 'branding-identity', 'website-design-development', 'ecommerce-solutions'],
),
dict(
 slug='mobile-app-development',
 cat='Software Development',
 icon='ph-device-mobile',
 name='Mobile App Development',
 title='Mobile App Development Company: iOS and Android | QivaLabs',
 desc='Mobile app development from $6,000: iOS and Android apps in React Native, Flutter or native code, from Figma prototype to store launch. Fixed quotes.',
 h1='Mobile App Development Company',
 tagline='iOS and Android apps, designed, built and taken through store review by one team.',
 card='iOS and Android apps, designed, built and taken through store review by one team.',
 keywords=['mobile app development company', 'app development company', 'mobile app development', 'app development cost', 'flutter app development', 'react native development'],
 starts='a simple app with little or no backend, such as a catalogue, menu or event app, on iOS and Android',
 drivers='User accounts, payments, an admin panel, real-time features like chat or tracking, integrations, and whether you need native Swift and Kotlin instead of one cross-platform codebase.',
 body='''
We build mobile apps for iPhone and Android, along with the server, admin panel and store listings they need. Our starting price covers a simple app with little or no backend, such as a catalogue, menu or event app, on both platforms.

## Should you build native or cross-platform?

| Approach | Choose it when | Trade-off |
|---|---|---|
| React Native | You want one codebase for a typical business app | Some device features need native code |
| Flutter | The design must look identical on both platforms | Smaller hiring pool than JavaScript |
| Native Swift and Kotlin | You need top performance or the newest device features | Two codebases to pay for |

React Native is our usual choice.

## How does an app project run?

We make a clickable prototype of the main screens in Figma, and your team taps through it before any code exists. That's the cheap moment to change your mind.

Then we build the app and its back end together: sign-in, APIs, notifications and analytics. You get test builds on your own phone as we go. We submit to the App Store and Google Play and deal with any review questions.

## What does an app cost after launch?

Plan for updates. New iOS and Android versions arrive every year, and libraries need security patches. Our guide to [app development cost in 2026](/blog/app-development-cost-2026) covers the yearly figures, and there's a separate one for [apps in Dubai](/blog/mobile-app-development-dubai-guide).
''',
 includes=['iOS and Android development', 'React Native or Flutter cross-platform apps', 'UX wireframes and Figma prototypes', 'Back-end APIs for mobile', 'Push notifications', 'App Store and Google Play submission', 'Crash reports and analytics (Firebase, Sentry)', 'Post-launch maintenance and updates'],
 faq=[
  ('How long does it take to build an app?', 'A first version of most business apps takes three to five months, including design, testing and store review. Cutting features is the surest way to shorten that.'),
  ('Do you submit the app to the App Store and Google Play?', 'Yes. We handle both submissions and the review questions, and set up crash reports and analytics. The developer accounts are in your name.'),
  ('Can you take over an app another team started?', "Often, yes. We review the code first and tell you whether it's cheaper to continue or rebuild."),
 ],
 related=['custom-software-development', 'ui-ux-design', 'api-development-integration', 'quality-assurance-testing'],
),
dict(
 slug='custom-software-development',
 cat='Software Development',
 icon='ph-code',
 name='Custom Software Development',
 title='Custom Software Development Company | QivaLabs',
 desc='Custom software development from $5,000: internal tools, portals, billing engines and web apps, built in phases with a fixed quote. You own the code.',
 h1='Custom Software Development Company',
 tagline='Software built around how your business already works, delivered in phases so you can use it early.',
 card='Software built around how your business already works, delivered in phases so you can use it early.',
 keywords=['custom software development company', 'custom software development services', 'software development company', 'software development cost', 'software development outsourcing'],
 starts='a small internal tool or portal with logins, roles and one core workflow',
 drivers='The number of workflows and user roles, integrations with other systems, reporting, and how much existing data has to be moved across.',
 body='''
Custom software is a program built for one business and its way of working. We build internal tools, customer portals, billing engines and approval systems. Our starting price covers a small tool with logins, user roles and one main workflow.

## When is custom software worth it?

When no ready product fits, or when your process is the reason customers pick you. If something off the shelf does about 80 percent of the job, buy that. We'll say so, and we can help you [connect it](/services/third-party-system-integration) to what you already use.

## How do you keep the budget under control?

We begin with discovery. We map how the work gets done today, find where it gets stuck and write down exactly what the software must do. That document is what the fixed quote covers.

Then we build in phases, with the most important workflow first. Your team uses it while we build the next part, and what they tell us often changes the plan for the better.

## What will it be built with?

React and Next.js for the screens, Node.js or Python behind them, PostgreSQL or MySQL for the data, and AWS or Google Cloud for hosting. These are common tools, so you can hire other developers for them later. You get the documentation, a handover session and full ownership of the code.
''',
 includes=['Requirements discovery and process mapping', 'System architecture and technical design', 'Phased development (front end and back end)', 'Database design', 'APIs and third-party integrations', 'User acceptance testing (UAT)', 'Deployment and go-live support', 'Documentation and handover'],
 faq=[
  ('How much does custom software cost?', 'The price depends on the number of workflows, user roles and integrations, and how much old data has to move. Send a brief and you get a fixed quote within 48 hours. Our [cost guide for India](/blog/custom-software-development-cost-india-2026) shows typical ranges there.'),
  ('Can you work with our in-house developers?', 'Yes. We can join your repository and code reviews as an extra team, or take one product from start to finish.'),
  ('What if we want to change something halfway through?', 'Small changes fit inside the phase. For larger ones, we write down the effect on cost and time and you decide before we start.'),
 ],
 related=['enterprise-web-applications', 'api-development-integration', 'saas-product-development', 'crm-erp-solutions'],
),
dict(
 slug='crm-erp-solutions',
 cat='Software Development',
 icon='ph-stack',
 name='CRM and ERP Software',
 title='CRM and ERP Software Development Company | QivaLabs',
 desc='CRM and ERP software development and Zoho setup from $2,500: sales, stock, billing and reports in one system, with data migration and training.',
 h1='CRM and ERP Software Development',
 tagline="Sales, stock, billing and reports in one system, whether that's Zoho or something built for you.",
 card="Sales, stock, billing and reports in one system, whether that's Zoho or something built for you.",
 keywords=['erp software development company', 'crm development company', 'custom erp software', 'zoho implementation', 'erp for small business'],
 starts='a Zoho CRM setup with your sales pipeline, custom fields, automations and data import',
 drivers='Custom modules beyond Zoho, the number of users and branches, inventory and accounting depth, integrations, and data migration from older systems.',
 body='''
A CRM keeps track of customers and sales. An ERP runs the rest: stock, purchases, billing and accounts. We set up Zoho, build custom systems and connect the two. Our starting price covers a Zoho CRM with your sales pipeline, automations and imported data.

## Should you buy Zoho or build your own?

Zoho CRM or Zoho One covers sales, books, inventory and support, and most of it needs configuring more than coding. For many small and mid-sized companies, that's enough.

Build custom modules when your workflow is unusual and Zoho would need constant workarounds. For hotels, restaurants and shops, our own [Qiva ERP](/qiva-erp) and [QivaPOS](/qivapos) can cost less than either.

## How does the switch happen?

We map how leads, orders, stock and invoices move through your business now. Then we set up the new system, move your data across and check the numbers against the old one. Your team gets training before the old system is switched off.

## CRM or ERP first?

If you lose deals because nobody follows up, start with a CRM. If stock and invoices keep going wrong, start with an ERP. We compare both in [CRM vs ERP](/blog/crm-vs-erp-which-does-your-business-need).
''',
 includes=['Process mapping and system selection', 'Zoho CRM or Zoho One setup', 'Custom CRM or ERP modules', 'Sales pipeline and lead management', 'Inventory and order management', 'Billing, invoicing and finance modules', 'Data migration from your current systems', 'Team training and ongoing support'],
 faq=[
  ('Can you move our data from spreadsheets?', 'Yes. We clean up duplicates, match the columns to the new system and do a test import for you to check before the real one.'),
  ('Can the system connect to our accounting software?', "Yes. We connect to tools such as Tally, QuickBooks, Xero and Zoho Books, so invoices don't get typed twice."),
  ('How many users can it handle?', 'Zoho is priced per user by Zoho. A system we build for you has no per-user fee, only hosting and support.'),
 ],
 related=['custom-software-development', 'business-automation', 'api-development-integration', 'ai-integrated-automation'],
),
dict(
 slug='saas-product-development',
 cat='Software Development',
 icon='ph-rocket-launch',
 name='SaaS Product Development',
 title='SaaS Development Company: MVP to Launch | QivaLabs',
 desc='SaaS development for founders from $12,000: MVP with sign-up, Stripe subscriptions, tenant admin and one core feature, at a fixed price for version one.',
 h1='SaaS Development Company for Startups',
 tagline='We build your first version, with sign-up, billing and one feature people will pay for.',
 card='We build your first version, with sign-up, billing and one feature people will pay for.',
 keywords=['saas development company', 'mvp development company', 'saas mvp development', 'startup app development', 'saas product development services'],
 starts='an MVP with sign-up, Stripe subscriptions, a tenant admin area and one core feature',
 drivers='The number of core features, usage-based billing, enterprise sign-in (SSO), integrations and compliance requirements.',
 body='''
SaaS development is building software that customers use online and pay for by subscription. Our starting price covers an MVP: sign-up, Stripe subscriptions, a tenant admin area and one core feature.

## What should go into a SaaS MVP?

The smallest version somebody would pay for. We ask what job customers want done, then cut everything that doesn't help with it. Expect us to argue about scope, because an MVP with too much in it is one of the most expensive mistakes founders make.

## Which technical choices are hard to change later?

- How customers' data is separated: a schema per tenant or row-level isolation
- Sign-in, roles and permissions
- Billing, with webhooks for every Stripe event
- Usage metering, if you'll charge by usage

We settle these before the first line of code. Most other things can change after launch.

## What will you need to run the product?

An admin dashboard to find customers and fix their problems, onboarding emails, and basic usage tracking so you notice when somebody stops logging in. We know this from running our own product, [WaitJI AI](/portfolio/waitji-ai).
''',
 includes=['SaaS architecture (multi-tenancy, sign-in, billing)', 'MVP scope and product roadmap', 'Front end (React, Next.js)', 'Back-end APIs (Node.js, Python)', 'Subscription billing (Stripe)', 'Customer admin dashboard and settings', 'Onboarding flow design and build', 'Usage analytics and customer health tracking'],
 faq=[
  ('How long does a SaaS MVP take?', 'It depends on the core feature. You get a timeline with milestones in the fixed quote, and you can try working builds along the way.'),
  ('Who owns the code and the product?', 'You do. All code and IP are assigned to you, and the repository, cloud and Stripe accounts are in your name.'),
  ('Can you keep developing the product after launch?', 'Yes. We can continue as your development team or hand over to people you hire, with documentation.'),
 ],
 related=['custom-software-development', 'enterprise-web-applications', 'devops-infrastructure', 'ui-ux-design'],
),
dict(
 slug='enterprise-web-applications',
 cat='Software Development',
 icon='ph-users-three',
 name='Enterprise Web Applications',
 title='Enterprise Web Application Development | QivaLabs',
 desc='Enterprise web application development from $15,000: role-based access, SSO, audit logs, dashboards and load testing on Next.js, Node.js and PostgreSQL.',
 h1='Enterprise Web Application Development',
 tagline='Web applications for many users, strict permissions and connections to older systems.',
 card='Web applications for many users, strict permissions and connections to older systems.',
 keywords=['enterprise web application development', 'enterprise software development', 'web application development company', 'web portal development', 'b2b portal development'],
 starts='a first phase with role-based access, SSO, audit logs and one core module',
 drivers='The number of modules and roles, legacy integrations, uptime and compliance requirements, and expected load.',
 body='''
An enterprise web application is browser-based software for a large organisation, with many user roles, heavy use and links to older systems. Our starting price covers a first phase: role-based access, single sign-on, audit logs and one core module.

## What makes enterprise software different?

Permissions, mainly. Different people must see different data, and somebody has to be able to prove later who changed what. It also has to stay up when everybody logs in at nine o'clock, and make sense to a developer who joins in five years.

## How do you plan the architecture?

Before coding, we agree how data moves, where the parts divide, how sign-in works and how the system recovers from a failure. You get that in writing and can have your own team review it.

We build with Next.js, Node.js, PostgreSQL and Redis on AWS or Google Cloud, set up in Terraform. Automated tests run on every change, and a bad release can be rolled back quickly.

## How is it kept secure?

Data is encrypted in storage and in transit. Every action goes into an audit log. We review security during development and run load tests before launch.
''',
 includes=['Architecture design and technical spec', 'Role-based access control (RBAC)', 'High-availability infrastructure', 'Real-time features (WebSockets, live dashboards)', 'Audit logs and compliance reports', 'SSO and enterprise sign-in (SAML, OAuth)', 'Performance tuning and load testing', 'CI/CD pipeline and automated tests'],
 faq=[
  ('Can you connect to our existing systems?', "Yes. We integrate through APIs where they exist and through the database or a middleware layer where they don't."),
  ('Do you support single sign-on?', 'Yes. SSO is part of the first phase, and we connect it to the identity provider your company already uses.'),
  ('Can it be hosted in our own cloud account?', 'Yes, and we recommend it. You keep control of the data and the bill.'),
 ],
 related=['custom-software-development', 'crm-erp-solutions', 'cloud-solutions-migration', 'devops-infrastructure'],
),
dict(
 slug='loan-origination-software',
 cat='Software Development',
 icon='ph-currency-inr',
 name='Loan Origination Software',
 title='Loan Origination Software Development for NBFCs | QivaLabs',
 desc='Loan origination software for NBFCs, MFIs and digital lenders: online applications, KYC, bureau checks, approvals, e-sign and disbursal in one system.',
 h1='Loan Origination Software (LOS) Development',
 tagline='One system that takes a loan from application to disbursement, with every step on record.',
 card='One system that takes a loan from application to disbursement, with every step on record.',
 keywords=['loan origination software', 'loan origination system', 'los software for nbfc', 'digital lending platform', 'loan management software development'],
 starts='a first release covering online applications, KYC, credit rules and approvals',
 drivers='The number of loan products, bureau and bank integrations, credit-scoring logic, collections and the volume you need to handle.',
 body='''
Loan origination software handles a loan from the application to the payout: KYC, credit checks, approvals, documents and disbursement. We build it for NBFCs, microfinance institutions and digital lenders, around your own credit policy.

## What does a loan origination system include?

1. Applications on web and mobile
2. KYC through Aadhaar, PAN and DigiLocker
3. Credit rules you can change, using CIBIL, Experian or CRIF data
4. Approvals with limits and delegation
5. Sanction letters and agreements, with e-sign
6. Disbursement by NEFT or IMPS
7. EMI schedules, collections and overdue tracking

You can start with the first few and add the rest. We also build auto loan workflows.

## How does it help with compliance?

RBI's digital lending rules expect clear records and consent. The system logs every action, encrypts data and keeps the full history ready for an auditor. Access follows the job: a loan officer, a credit analyst and a branch manager each see different screens.

## Will it work with our core banking system?

Yes, through documented APIs. If your current system has none, we look at the database or a middleware layer and tell you what's possible before you commit.
''',
 includes=['Loan application portal (web and mobile)', 'KYC integration (Aadhaar, PAN, DigiLocker)', 'Credit bureau integration (CIBIL, Experian, CRIF)', 'Configurable credit scoring and decision engine', 'Multi-level approval workflows', 'Document generation and e-sign', 'Disbursement and bank API integration', 'EMI schedules, collections and overdue tracking'],
 faq=[
  ('Can we change the credit rules without a developer?', 'Yes. Your team can edit score cut-offs, limits and required documents in the admin area, and every change is logged.'),
  ('Can lenders outside India use it?', 'The workflow carries over, but KYC, credit bureaus and payments have to be rebuilt for your country. We scope that part separately.'),
  ('Do you support co-lending or several branches?', 'We can build branch and partner hierarchies with separate limits and reports. Tell us your structure in the brief so the quote covers it.'),
 ],
 related=['custom-software-development', 'enterprise-web-applications', 'api-development-integration', 'payment-gateway-integration'],
),
dict(
 slug='api-development-integration',
 cat='Software Development',
 icon='ph-gear-six',
 name='API Development and Integration',
 title='API Development and Integration Services | QivaLabs',
 desc='API development and integration from $1,200: custom REST and GraphQL APIs, Shopify, Zoho, Tally and WhatsApp links, with retries, logs and alerts.',
 h1='API Development and Integration Services',
 tagline='We connect your systems so orders, customers and stock move between them without retyping.',
 card='We connect your systems so orders, customers and stock move between them without retyping.',
 keywords=['api development services', 'api integration services', 'api development company', 'rest api development', 'custom api development'],
 starts='one custom API, or an integration between two systems with retries and logging',
 drivers='The number of systems and endpoints, older systems with no API, data volume, and real-time versus scheduled sync.',
 body='''
An API lets one system read from or write to another. We build custom REST and GraphQL APIs and connect tools that already have them. Our starting price covers one custom API, or one integration between two systems with retries and logging.

## What do businesses connect most often?

- Shopify orders to Tally or Zoho Books
- Zoho CRM to WhatsApp or Twilio
- A custom ERP to Amazon or Flipkart listings
- Payment gateways to order management
- Field apps to an office database

## What if a system has no API?

It can usually still be connected. We read from the database, write a small adapter or, as a last resort, automate the screens. That last option breaks more easily, and we'll warn you if it's the only one.

## What happens when a connection fails?

Failures happen, so we plan for them. A failed call is tried again. If it still doesn't work, the message goes to a queue where nothing gets lost, and we get an alert. The logs show what went wrong and when.
''',
 includes=['REST and GraphQL API design and build', 'Third-party API integration (Zoho, Razorpay, WhatsApp and others)', 'Webhooks and event-driven integration', 'Middleware and data transformation', 'Authentication and security (OAuth2, API keys, JWT)', 'API documentation (Swagger/OpenAPI)', 'Error handling, retries and dead-letter queues', 'Integration monitoring and health dashboards'],
 faq=[
  ('Do you write API documentation?', 'Yes. Every API comes with OpenAPI (Swagger) documentation, so your developers or partners can use it without asking us.'),
  ('How do you keep an API secure?', 'We use OAuth2, API keys or signed tokens, limit what each key can do, and rate-limit traffic. All of it runs over HTTPS.'),
  ('Can you build an API for our mobile app?', 'Yes. We design it with the app team so screens load what they need in as few calls as possible.'),
 ],
 related=['custom-software-development', 'business-automation', 'payment-gateway-integration', 'third-party-system-integration'],
),
dict(
 slug='third-party-system-integration',
 cat='Software Development',
 icon='ph-arrow-square-out',
 name='Third-Party Integration',
 title='System Integration Services: CRM, ERP, Stores | QivaLabs',
 desc='System integration from $800: connect Salesforce, HubSpot, Zoho, Xero, QuickBooks, Tally, SAP Business One, Shopify and WhatsApp, with monitoring.',
 h1='Third-Party System Integration Services',
 tagline='Your CRM, accounts, store and support tools sharing the same data.',
 card='Your CRM, accounts, store and support tools sharing the same data.',
 keywords=['system integration services', 'crm integration services', 'erp integration services', 'software integration company', 'zapier integration expert'],
 starts='a two-way sync between two tools, such as Shopify and your accounting software',
 drivers='How many tools are involved, whether one of them is a legacy system, data volume and the business rules for resolving conflicts.',
 body='''
System integration makes the software you already pay for share data. Our starting price covers a two-way sync between two tools, such as Shopify and your accounting software, with alerts if it stops.

## Can Zapier or Make do the job?

Often, yes. Simple flows such as "new order, create invoice" run well on Make, Zapier or n8n, and we'll set them up there because it's cheaper.

You need custom middleware when volumes are high, an old system is involved or the rules are complicated. We write that in Node.js or Python, with queues and monitoring.

## Which tools do you connect?

Salesforce, HubSpot, Zoho, Xero, QuickBooks, Tally, SAP Business One, Shopify, WooCommerce, Magento, WhatsApp Business API, Twilio, Google Workspace, Microsoft 365, Shiprocket and Delhivery. If yours isn't here, ask. Most modern tools have an API.

## Which record wins when two systems disagree?

That's a business decision, and we settle it with you before building. For example, the CRM might own customer details while the accounting tool owns invoice status. Written rules prevent the slow drift that ruins most syncs.
''',
 includes=['Mapping of your current tools and dependencies', 'API-to-API integrations', 'Middleware and ETL pipelines', 'Make, Zapier and n8n workflows', 'Legacy system integration (database level or UI automation)', 'Data transformation and field mapping', 'Two-way sync with conflict rules', 'Monitoring and failure alerts'],
 faq=[
  ('Will an integration slow down our systems?', "No. Heavy work runs in the background through a queue, and we stay within each tool's rate limits."),
  ('What happens when one of the tools changes its API?', 'Monitoring picks up the failure and alerts us. With a [maintenance plan](/services/maintenance-amc) we fix it as part of the service.'),
  ('Can you clean up duplicate records first?', "Yes. We match and merge duplicates before switching the sync on, so they don't spread."),
 ],
 related=['api-development-integration', 'business-automation', 'crm-erp-solutions', 'custom-software-development'],
),
dict(
 slug='payment-gateway-integration',
 cat='Software Development',
 icon='ph-credit-card',
 name='Payment Gateway Integration',
 title='Payment Gateway Integration Services | QivaLabs',
 desc='Payment gateway integration from $500: Stripe, PayPal, Square, Razorpay, PayU and UPI, with subscriptions, refunds, webhooks and reconciliation.',
 h1='Payment Gateway Integration Services',
 tagline='Checkout that takes the cards, wallets and currencies your customers use.',
 card='Checkout that takes the cards, wallets and currencies your customers use.',
 keywords=['payment gateway integration', 'stripe integration services', 'payment integration developer', 'razorpay integration', 'subscription billing integration'],
 starts='one gateway integrated into your website or app, with webhooks and refunds',
 drivers='Subscriptions, split or marketplace payments, several gateways or currencies, and a reconciliation dashboard for your finance team.',
 body='''
Payment gateway integration connects your website or app to a provider that takes card, wallet or bank payments. Our starting price covers one gateway, with webhooks and refunds working.

## Which payment gateway should you use?

| Where you sell | Gateways we integrate |
|---|---|
| US, UK, Europe, Australia | Stripe, PayPal, Square |
| India | Razorpay, PayU, Cashfree, CCAvenue, with UPI and EMI |

QivaLabs is a registered Razorpay reseller partner, so we can help open that account too. In the UAE we connect the gateway your bank or provider supports.

## What should a payment setup handle?

More than the first payment. Refunds, failed renewals, disputes and payments that complete minutes later all need handling. We use webhooks to confirm each one, so an order isn't shipped unpaid or cancelled by mistake.

Subscriptions, payment links, split payments for marketplaces and several currencies can be added.

## How are card details kept safe?

They never touch your server. The gateway's hosted page or token takes the card, which keeps your PCI DSS work small. Your finance team gets a dashboard and exports that match the bank.
''',
 includes=['Gateway selection and account setup help', 'Stripe, Razorpay, PayU or Cashfree integration', 'UPI, card, net banking and wallet payments', 'Subscriptions and recurring billing', 'Webhooks for payment events', 'Refund and dispute flows', 'Payment dashboard and reconciliation exports', 'PCI-DSS compliance guidance'],
 faq=[
  ('How long does it take to go live?', 'The gateway has to approve your business account first, and that can take longer than the code. We send you the document list on day one.'),
  ('Can you add Apple Pay and Google Pay?', 'Yes, through gateways that support them, such as Stripe. We test on real devices before launch.'),
  ('Can customers pay in their own currency?', 'Yes, if your gateway account supports it. We show local prices and settle in the currency you choose.'),
 ],
 related=['ecommerce-solutions', 'custom-software-development', 'loan-origination-software', 'api-development-integration'],
),
dict(
 slug='quality-assurance-testing',
 cat='Software Development',
 icon='ph-check-circle',
 name='QA and Testing',
 title='Software Testing and QA Services | QivaLabs',
 desc='Software testing and QA from $800: manual, automated, API and load testing for web and mobile apps with Playwright, Cypress, Postman and k6.',
 h1='Software Testing and QA Services',
 tagline='We find the bugs first, starting with the parts of your app that cost the most when they break.',
 card='We find the bugs first, starting with the parts of your app that cost the most when they break.',
 keywords=['software testing services', 'qa testing services', 'mobile app testing services', 'test automation services', 'load testing services'],
 starts='a test plan and one full round of manual testing for a web or mobile app',
 drivers='The size of the app, automated test suites, devices and browsers covered, load testing, and how often you release.',
 body='''
QA testing checks that software does what it should before customers use it. Our starting price covers a test plan and one full round of manual testing for a web or mobile app, with a written bug report.

## What do you test first?

Whatever hurts most when it fails. Usually that's sign-up, payment and anything that changes data. We list those flows with you, add the odd cases people run into, and agree what counts as fixed.

## Manual or automated testing?

Manual testing suits new features and smaller apps, because a person notices things a script won't. Automated tests suit products that release often. They run on every code change and tell developers within minutes if something broke.

Most growing products need some of each. We write automated tests in Playwright or Cypress and test APIs in Postman.

## When do you need load testing?

Before a launch, a sale or a big campaign. We simulate traffic with k6 or JMeter, find the point where the app slows down and tell you what to fix.
''',
 includes=['Test strategy and plan', 'Manual functional and regression testing', 'Test case writing and management', 'Automated test suites (Playwright, Cypress)', 'API testing (Postman and automated)', 'Performance and load testing (k6, JMeter)', 'Cross-browser and cross-device testing', 'Bug reporting, tracking and retesting'],
 faq=[
  ('Can you test an app another company built?', 'Yes. We need access to a test version and a short walkthrough. Your developers get clear steps to reproduce each bug.'),
  ('Which devices and browsers do you cover?', 'We agree the list from your own visitor data, usually current versions of Chrome, Safari, Edge and Firefox plus common iPhones and Android phones.'),
  ('What do I get at the end?', 'A report with every bug, its severity, screenshots and steps to reproduce, and a retest once your team has fixed them.'),
 ],
 related=['custom-software-development', 'devops-infrastructure', 'mobile-app-development', 'enterprise-web-applications'],
),
dict(
 slug='ai-integrated-automation',
 cat='AI & Automation',
 icon='ph-robot',
 name='AI Agents and Chatbots',
 title='AI Agent Development Company: Agents, Chatbots | QivaLabs',
 desc='AI agent and chatbot development from $2,000, built on Claude, GPT and open-source models and connected to your own data. Start with a paid pilot.',
 h1='AI Agent and Chatbot Development Company',
 tagline='AI agents and chatbots that work with your own data and tools, starting with one small pilot.',
 card='AI agents and chatbots that work with your own data and tools, starting with one small pilot.',
 keywords=['ai agent development company', 'ai development company', 'ai automation agency', 'ai chatbot development', 'agentic ai development', 'ai agents for business'],
 starts='a pilot AI assistant on one process, answering from your own data and running on real traffic',
 drivers='How many tools the agent connects to, how messy your documents and data are, the rules for what it may do alone, channels (website, WhatsApp, voice) and monthly volume. Model usage is billed separately at cost.',
 body='''
An AI agent is software that uses a language model to complete a task: it reads a request, looks things up and takes the next step in your systems. A chatbot only answers. We build both. Our starting price covers a pilot on one process, using your own data.

## What can an AI agent do for a business?

- Qualify leads and add them to your CRM
- Turn emailed orders into ERP entries
- Answer customer questions from your catalogue, policies and past tickets
- Read invoices, contracts and forms, and enter the data
- Sort support requests and draft replies for your team to check

Pick the one that takes the most staff time today. That's where a pilot proves something.

## How do you stop it making mistakes?

The agent answers from your documents and shows where the answer came from. We limit what it may do alone, check its output, and send anything uncertain to a person. Most of our build time goes into this part, since the model itself is the easy bit.

We track the cost of every run, so you know what a task costs before you scale it.

## Which AI models do you use?

Claude from Anthropic, GPT from OpenAI and open-source models. We choose by testing them on your task. For sensitive data we can use self-hosted models or Azure OpenAI in a region you pick.

For budgets, read [what an AI agent costs in 2026](/blog/ai-agent-development-cost-small-business), or [AI chatbot costs in India](/blog/ai-chatbot-development-small-businesses-india).
''',
 includes=['AI opportunity assessment and ROI mapping', 'LLM integration (Claude, GPT, open-source models)', 'Website and WhatsApp AI chatbots', 'AI agents with tool use and human hand-off', 'Document processing with OCR and AI extraction', 'AI classification and routing', 'Knowledge base (RAG) on your own documents', 'AI cost monitoring and output checks'],
 faq=[
  ('How long does an AI pilot take?', 'Most of it depends on how ready your data is. The quote gives you a timeline, and the pilot runs on real work with a person checking the results.'),
  ('Will our data be used to train AI models?', "We use business API accounts and settings that keep your data out of training, and we confirm the provider's current terms with you before starting. Self-hosted models are an option if nothing may leave your servers."),
  ('What does it cost to run each month?', 'You pay the model provider for usage, plus hosting. Both depend on volume, so we measure them during the pilot and give you a figure before the full build.'),
 ],
 related=['business-automation', 'business-process-automation', 'custom-software-development', 'crm-erp-solutions'],
),
dict(
 slug='business-automation',
 cat='AI & Automation',
 icon='ph-whatsapp-logo',
 name='Business Automation and WhatsApp Bots',
 title='Business Automation Services: n8n, Zapier, WhatsApp | QivaLabs',
 desc='Business automation services from $900: n8n, Make and Zapier workflows, WhatsApp bots, reports and CRM sync, with an alert whenever something stops.',
 h1='Business Automation Services and WhatsApp Bots',
 tagline='We hand data entry, reminders and reports to software that tells you when something goes wrong.',
 card='We hand data entry, reminders and reports to software that tells you when something goes wrong.',
 keywords=['business automation services', 'workflow automation services', 'n8n automation agency', 'zapier expert', 'whatsapp chatbot development'],
 starts='one automated workflow, such as WhatsApp order confirmations or payment reminders',
 drivers='The number of workflows, the WhatsApp Business API and its message fees, old software with no API, and the reports you want sent.',
 body='''
Business automation uses software to do repeat work, such as copying data, sending reminders or building reports. Our starting price covers one workflow, for example order confirmations or payment reminders sent on WhatsApp.

## What should you automate first?

Something that happens every day, follows clear rules and annoys whoever does it. Invoice entry, sales follow-ups, stock alerts and weekly reports are common first picks. If a task needs judgement each time, leave it with a person or look at an [AI agent](/services/ai-integrated-automation).

## n8n, Make or Zapier?

| Tool | Good for | Cost note |
|---|---|---|
| Zapier | Simple links between popular apps | Price rises with the number of tasks |
| Make | Longer flows with branches | Usually cheaper per step |
| n8n | High volume, or data that must stay on your server | Free to self-host, but needs a server |

When none of them fits, we write a small script.

## Can you automate WhatsApp?

Yes, on the official WhatsApp Business API. A bot can take orders, send reminders and answer common questions. Our [WhatsApp automation guide](/blog/whatsapp-business-api-automation-guide) explains the message fees and setup.
''',
 includes=['Process audit and automation map', 'WhatsApp Business API bots', 'Workflow automation (n8n, Make, Zapier, custom)', 'RPA for software with no API', 'Automated reports and dashboards', 'Email and notification automation', 'Approval workflows', 'Monitoring and failure alerts'],
 faq=[
  ('How will I know if an automation breaks?', 'You get an alert by email or chat with the reason. Nothing fails silently, and the run can be repeated once the cause is fixed.'),
  ('Do we need new software?', "Usually not. We work with the tools you have and only suggest a new one if something can't be connected."),
  ('Can my team change the workflows later?', 'Yes. Flows in Zapier, Make or n8n are visual, and we show your team how to edit them.'),
 ],
 related=['ai-integrated-automation', 'business-process-automation', 'api-development-integration', 'crm-erp-solutions'],
),
dict(
 slug='business-process-automation',
 cat='AI & Automation',
 icon='ph-clock-countdown',
 name='Business Process Automation',
 title='Business Process Automation (BPA) Services | QivaLabs',
 desc='Business process automation from $3,000: procure to pay, order to cash and onboarding mapped, automated and tracked, with approvals and an audit trail.',
 h1='Business Process Automation Services',
 tagline='We automate a whole process, including the hand-offs between people where work usually waits.',
 card='We automate a whole process, including the hand-offs between people where work usually waits.',
 keywords=['business process automation services', 'business process automation', 'workflow automation company', 'procure to pay automation', 'order to cash automation'],
 starts='one end-to-end process mapped, automated and monitored, with approvals and an audit trail',
 drivers='The number of steps, systems and approvers, legacy systems, AI steps that need judgement, and the training your team needs.',
 body='''
Business process automation, or BPA, covers a process from start to finish, across departments and systems. Our starting price covers one process, mapped, automated and monitored, with approvals and an audit trail.

## How is BPA different from simple automation?

Simple automation speeds up one step. BPA looks at the gaps between steps, because that's where work sits waiting. An invoice might take two minutes to approve and spend four days in somebody's inbox.

## Which processes suit it?

- Procure to pay: request, approval, purchase order, receipt, payment
- Order to cash: order, fulfilment, shipping, invoice, reconciliation
- Hiring to exit: offer, onboarding, system access, payroll
- Compliance: request, evidence, review, sign-off, archive

## How do you go about it?

We write down how the process runs today, including the unofficial parts. Then we remove steps nobody needs, and only after that do we build. People still handle exceptions and approvals, and managers can see where each case is.
''',
 includes=['Documentation of the current process', 'Design of the new process', 'Workflow platform setup', 'Cross-system integration', 'Approval and escalation rules', 'Exception handling with human checkpoints', 'Process dashboards and KPIs', 'Team training and change support'],
 faq=[
  ('Do we have to replace our current systems?', 'No. We connect the ones you have. Older software with no API can be handled with a database link or screen automation.'),
  ('How do you measure whether it worked?', 'We record how long the process takes and how often it goes wrong before we start, then compare the same numbers afterwards.'),
  ("What if staff don't want to use it?", "We involve the people who do the job when mapping it, and train them before launch. A process that ignores how they work won't last."),
 ],
 related=['business-automation', 'ai-integrated-automation', 'api-development-integration', 'crm-erp-solutions'],
),
dict(
 slug='cloud-solutions-migration',
 cat='IT Infrastructure',
 icon='ph-cloud',
 name='Cloud Migration',
 title='Cloud Migration Services: AWS, Azure, GCP | QivaLabs',
 desc='Cloud migration services from $1,500: move apps and databases to AWS, Azure or Google Cloud in your region, with backups, rollback and cost alerts.',
 h1='Cloud Migration Services',
 tagline='We move your apps and databases to AWS, Azure or Google Cloud, one system at a time.',
 card='We move your apps and databases to AWS, Azure or Google Cloud, one system at a time.',
 keywords=['cloud migration services', 'aws migration services', 'azure migration services', 'cloud migration company', 'cloud migration cost'],
 starts='moving one application and its database to AWS, Azure or Google Cloud, with backups and cost alerts',
 drivers='The number of applications and databases, downtime limits, containerisation, compliance and whether you want us to manage the cloud afterwards. Cloud provider bills are separate.',
 body='''
Cloud migration means moving applications and data from your own servers or old hosting to a provider such as AWS, Azure or Google Cloud. Our starting price covers one application and its database, with backups and cost alerts set up.

## When is it worth moving?

When your hosting is slow or unreliable, hardware needs replacing, or you can't add capacity fast enough. If a small site runs fine where it is, stay there. Simpler platforms can also be cheaper than AWS for modest projects.

## How do you avoid downtime?

We move the least important systems first. Each one runs in both places until we've checked it, then we switch over at a quiet hour. Every step can be undone.

The new setup is written in Terraform, so it can be rebuilt exactly if something goes wrong.

## Will the bill surprise us?

It can, which is why we set budgets and alerts on the first day. After a few weeks we resize what's bigger than it needs to be. You pay the cloud provider directly, in your own account.
''',
 includes=['Readiness assessment and cost model', 'Cloud architecture (AWS, GCP or Azure)', 'Infrastructure as code (Terraform)', 'Database migration and tuning', 'Containerisation (Docker, Kubernetes)', 'Phased migration with rollback plans', 'Cost monitoring and right-sizing', 'Backups and disaster recovery'],
 faq=[
  ('AWS, Azure or Google Cloud?', 'Choose Azure if your company already runs on Microsoft tools, and Google Cloud for heavy data work. AWS has the widest range and suits most other cases. We work with all three.'),
  ('Can our data stay in our own country?', 'Yes, if the provider has a region there. We host in the US, UK, EU, Sydney, UAE or Mumbai regions, in your account.'),
  ('Can you manage the cloud after the move?', 'Yes, as a monthly service that covers updates, monitoring, backups and cost checks.'),
 ],
 related=['devops-infrastructure', 'enterprise-web-applications', 'database-design-management', 'cybersecurity-solutions'],
),
dict(
 slug='devops-infrastructure',
 cat='IT Infrastructure',
 icon='ph-git-branch',
 name='DevOps and Infrastructure',
 title='DevOps Services: CI/CD, Docker, Kubernetes | QivaLabs',
 desc='DevOps services from $1,500: CI/CD pipelines, Docker, Kubernetes, Terraform and monitoring, so your team can release often and recover quickly.',
 h1='DevOps Services',
 tagline='Automated releases, repeatable servers and monitoring that spots problems before your customers do.',
 card='Automated releases, repeatable servers and monitoring that spots problems before your customers do.',
 keywords=['devops services', 'devops consulting services', 'ci cd pipeline setup', 'kubernetes consulting', 'devops as a service'],
 starts='a CI/CD pipeline with Docker for one application, deploying to staging and production',
 drivers='The number of services and environments, Kubernetes, infrastructure as code for everything, and monitoring depth.',
 body='''
DevOps is the setup that gets code from a developer's laptop to your customers safely. Our starting price covers a CI/CD pipeline with Docker for one application, deploying to staging and production.

## What does a CI/CD pipeline do?

Each time a developer pushes code, it runs the tests, builds the app and deploys it. If a test fails, the release stops. We set this up in GitHub Actions, GitLab CI or Bitbucket Pipelines, whichever you use.

## Do you need Kubernetes?

Probably not at first. Docker on a managed service handles most apps with far less work. Kubernetes makes sense with many services, uneven traffic or a team that can look after it. We set up both, on EKS, GKE or your own servers.

## What should you monitor?

Errors, response times and the numbers your business depends on, such as orders per hour. We use Prometheus and Grafana for metrics, Loki or ELK for logs and Sentry for errors, and tune the alerts so people don't learn to ignore them.
''',
 includes=['CI/CD pipelines (GitHub Actions, GitLab CI)', 'Docker containers and image registry', 'Kubernetes setup and management', 'Infrastructure as code (Terraform)', 'Linux server setup and hardening', 'Monitoring and alerts (Prometheus, Grafana)', 'Central logging (ELK, Loki)', 'Automated backups and disaster recovery'],
 faq=[
  ('Can you work with our existing servers?', 'Yes. We work on AWS, Google Cloud, Azure and your own Linux servers, and improve them step by step.'),
  ('What is infrastructure as code?', 'Your servers, databases and networks are described in files, usually Terraform. They can be reviewed, tracked and rebuilt the same way each time.'),
  ('Will our developers be able to run it without you?', 'Yes. We document the setup and walk your team through it, and you own all the accounts and code.'),
 ],
 related=['cloud-solutions-migration', 'enterprise-web-applications', 'cybersecurity-solutions', 'quality-assurance-testing'],
),
dict(
 slug='cybersecurity-solutions',
 cat='IT Infrastructure',
 icon='ph-shield-check',
 name='Cyber Security',
 title='Cyber Security Services for Small Business | QivaLabs',
 desc='Cyber security services from $1,200: vulnerability scans, penetration tests and fixes for web apps, servers and apps built with AI coding tools.',
 h1='Cyber Security Services for Small Businesses',
 tagline='We find the weak spots in your apps and servers, then help you fix the ones that matter.',
 card='We find the weak spots in your apps and servers, then help you fix the ones that matter.',
 keywords=['cyber security services for small business', 'penetration testing services', 'vulnerability assessment services', 'web application security testing', 'security audit'],
 starts='a vulnerability scan and security review of one web app, with a prioritised fix list',
 drivers='The number of apps and servers, a full penetration test, fixing the findings, and compliance paperwork such as GDPR, PCI-DSS or DPDP.',
 body='''
A security review finds the ways somebody could break into your systems and ranks them by risk. Our starting price covers a vulnerability scan and review of one web app, with a list of fixes in order of importance.

## What do attackers look for?

Easy ways in: old software, weak passwords, keys left in code and admin pages open to the internet. Small companies get hit because these gaps are common, whatever their size.

## Vulnerability scan or penetration test?

A scan is automated and catches known problems. In a penetration test, a person tries to get in the way an attacker would, and finds the mistakes in logic that scanners miss. Start with a scan. Pay for a penetration test if you hold sensitive data or a customer asks for one.

## Is an app built with AI coding tools safe?

Not by default. These tools often leave out access checks and leave secrets exposed. Our own product, [Hakscan](https://hakscan.online), scans for exactly that, and we can review the code by hand.
''',
 includes=['Security assessment and risk audit', 'Vulnerability scanning and penetration testing', 'Web application security (OWASP Top 10)', 'Security review for AI-built apps', 'Infrastructure hardening and configuration review', 'Multi-factor authentication and access review', 'Incident response planning', 'GDPR, PCI-DSS and DPDP compliance guidance'],
 faq=[
  ('Do you fix the problems or only report them?', 'Both. The report comes first, and we can do the fixes or work with your developers, then test again.'),
  ('Can you help with GDPR or PCI DSS?', "Yes. We put the technical controls and records in place for GDPR, UK GDPR, PCI DSS, Australia's Privacy Act, the UAE PDPL and India's DPDP Act. For legal advice, you'll still need a lawyer."),
  ('Will testing break our live site?', 'We test on a copy where we can. If we have to use the live site, we agree the hours and avoid anything that could take it down.'),
 ],
 related=['cloud-solutions-migration', 'devops-infrastructure', 'enterprise-web-applications', 'it-consulting'],
),
dict(
 slug='data-analytics-bi',
 cat='IT Infrastructure',
 icon='ph-chart-line-up',
 name='Data Analytics and BI',
 title='BI Dashboard and Data Analytics Services | QivaLabs',
 desc='Data analytics and BI dashboards from $1,800 in Power BI, Metabase or Looker Studio, built from your CRM, store, ERP and spreadsheets.',
 h1='Data Analytics and BI Dashboard Services',
 tagline='One dashboard everybody trusts, updated without anybody copying numbers into a spreadsheet.',
 card='One dashboard everybody trusts, updated without anybody copying numbers into a spreadsheet.',
 keywords=['data analytics services', 'bi dashboard development', 'power bi consulting services', 'business intelligence services', 'looker studio dashboard'],
 starts='one dashboard connected to up to three data sources, with automated refresh',
 drivers='The number of data sources and dashboards, a data warehouse, data cleaning, and custom React dashboards.',
 body='''
Business intelligence turns the data in your systems into numbers people can use. Our starting price covers one dashboard connected to up to three sources, such as your CRM, store and accounts, and refreshed automatically.

## Power BI, Metabase or Looker Studio?

| Tool | Good fit | Cost |
|---|---|---|
| Looker Studio | Marketing data and Google tools | Free |
| Metabase | Questions about your own database | Free if you host it |
| Power BI | Companies already on Microsoft 365 | Paid per user |

We also build custom dashboards in React when you want them inside your own product.

## Why do two reports show different numbers?

Because "sales" means one thing to finance and another to marketing. Before building, we agree on each definition with you and write it down. Then the data is cleaned and stored in one place, usually PostgreSQL or BigQuery, and every chart reads from there.

## What should a first dashboard show?

Five or six numbers you'd act on. Sales by product, cash due, cost per lead and stock running low are common ones. Charts nobody uses can go.
''',
 includes=['KPI and requirements workshop', 'Data source audit and integration plan', 'ETL pipelines (Python, Airbyte, Fivetran)', 'Data warehouse (PostgreSQL, BigQuery)', 'Dashboards (Metabase, Looker Studio, Power BI)', 'Automated reports sent on schedule', 'Data quality checks and anomaly alerts', 'Team training and dashboard documentation'],
 faq=[
  ('Can you use data from spreadsheets?', 'Yes. We read Excel and Google Sheets, along with databases and tools like Zoho, HubSpot and Shopify.'),
  ('How often does the data update?', 'As often as you need. Daily is enough for most reports, and hourly or live updates are possible where the source allows it.'),
  ('Can my team build their own charts?', "Yes. We train them on the tool, and the clean data underneath means their charts will match everybody else's."),
 ],
 related=['custom-software-development', 'business-process-automation', 'crm-erp-solutions', 'it-consulting'],
),
dict(
 slug='database-design-management',
 cat='IT Infrastructure',
 icon='ph-table',
 name='Database Design and Management',
 title='Database Design and Management Services | QivaLabs',
 desc='Database design, tuning and management from $900 for PostgreSQL, MySQL, MongoDB and Redis, including slow-query audits and tested backups.',
 h1='Database Design and Management Services',
 tagline="Databases that stay fast as they grow, with backups we've tested by restoring them.",
 card="Databases that stay fast as they grow, with backups we've tested by restoring them.",
 keywords=['database design services', 'database management services', 'database performance tuning', 'postgresql consulting', 'mysql performance tuning'],
 starts='a schema design for a new app, or a performance audit of one existing database',
 drivers='Database size, replication and high availability, migrations between engines, and ongoing management.',
 body='''
Database design decides how an application stores its data and how quickly it can find it again. Our starting price covers either a schema for a new app or a performance audit of one existing database.

## Why has our app become slow?

Often it's the database. A query that was instant with a thousand rows can take seconds with a million. We read the slow-query log, check the indexes and look for code that asks the database the same thing over and over. A few changes usually fix most of it.

## Which database should you use?

PostgreSQL, unless there's a reason not to. MySQL or MariaDB suits WordPress and older apps. MongoDB is for documents with varying fields, and Redis handles caching and sessions beside the main database.

## Are your backups any good?

You only know once you've restored one. We schedule backups, restore them to a test server and record how long it took. For systems that can't stop, we add a second copy that takes over if the first fails.
''',
 includes=['Schema design and normalisation', 'PostgreSQL, MySQL or MongoDB setup', 'Indexing and query tuning', 'Performance audit and slow-query analysis', 'Replication and high availability', 'Backup, restore and disaster recovery', 'Managed cloud databases (RDS, Cloud SQL, Atlas)', 'Monitoring and capacity planning'],
 faq=[
  ('Can you speed up a database without rebuilding it?', "Usually. Better indexes, rewritten queries and caching solve many cases. We only suggest changing the structure when those aren't enough."),
  ('Can you move us from MySQL to PostgreSQL?', 'Yes. We convert the schema, test the app against the copy and switch over in a planned window with a way back.'),
  ('Do you manage cloud databases?', 'Yes, including Amazon RDS, Google Cloud SQL and MongoDB Atlas.'),
 ],
 related=['custom-software-development', 'cloud-solutions-migration', 'devops-infrastructure', 'enterprise-web-applications'],
),
dict(
 slug='hosting-domain-management',
 cat='IT Infrastructure',
 icon='ph-cloud-check',
 name='Hosting and Domains',
 title='Managed Website Hosting and Domain Services | QivaLabs',
 desc='Managed hosting from $49 a month: hosting, domain, SSL, email records, backups and monitoring for your site, with every account in your name.',
 h1='Managed Hosting and Domain Management',
 tagline='We look after hosting, domains, SSL and email records, and every account stays in your name.',
 card='We look after hosting, domains, SSL and email records, and every account stays in your name.',
 keywords=['managed website hosting', 'managed hosting services', 'website hosting management', 'domain management services', 'managed vps hosting'],
 starts="managing one site's hosting, domain, SSL, email records and backups; the hosting provider's own fee is separate",
 drivers='The number of sites, a VPS you want us to run, traffic, and how fast you need us to respond.',
 body='''
Managed hosting means somebody else keeps your site online: server, SSL, backups, updates and monitoring. Our monthly price covers one site, its domain and its email records. The hosting provider's own fee is separate.

## Where should your website be hosted?

| Type of site | Where we'd host it |
|---|---|
| Next.js or static site | Vercel or Netlify |
| WordPress | Kinsta or WP Engine, or cPanel for a simple site |
| Custom app that needs full control | A VPS on DigitalOcean, Hetzner or AWS Lightsail |

## Why do our emails go to spam?

Usually because three DNS records are missing or wrong: SPF, DKIM and DMARC. They prove an email came from you. We set them up and check that your messages reach the inbox.

## What do you watch?

Uptime, disk space, memory, SSL expiry and whether last night's backup worked. You hear from us before a certificate or domain runs out.
''',
 includes=['Hosting selection and setup (Vercel, VPS, cPanel)', 'Domain registration and DNS', 'SSL certificates with auto-renewal', 'Email records (MX, SPF, DKIM, DMARC)', 'Server hardening and firewall', 'Uptime monitoring and alerts', 'Automated backups with restore tests', 'Performance and capacity alerts'],
 faq=[
  ('Can you move my site from another host?', "Yes. We copy it, test the copy and then switch the domain over, so visitors don't notice."),
  ('Will I be locked in?', 'No. The domain and hosting accounts are in your name, and we document the setup. You can leave whenever you like.'),
  ('What if the site goes down at night?', 'Monitoring alerts us straight away. If you need a guaranteed response time at any hour, add [24/7 support](/services/24-7-technical-support).'),
 ],
 related=['website-design-development', 'devops-infrastructure', 'seo-performance-optimization', 'maintenance-amc'],
),
dict(
 slug='maintenance-amc',
 cat='Support & Consulting',
 icon='ph-lifebuoy',
 name='Maintenance and AMC',
 title='Website Maintenance Services and AMC Plans | QivaLabs',
 desc='Website and app maintenance from $99 a month: updates, security patches, backups, monitoring and small changes, with a health check every quarter.',
 h1='Website and App Maintenance Services',
 tagline='A monthly plan that keeps your site or app updated, backed up and working.',
 card='A monthly plan that keeps your site or app updated, backed up and working.',
 keywords=['website maintenance services', 'website maintenance cost', 'app maintenance services', 'website maintenance packages', 'annual maintenance contract'],
 starts='monthly updates, backups, monitoring and small fixes for one brochure website',
 drivers='What we look after (a brochure site, an online store or a custom app), the monthly hours of changes included, and response times.',
 body='''
A maintenance plan, sometimes called an AMC (annual maintenance contract), keeps your website or software updated and secure after launch. Our starting price covers monthly updates, backups, monitoring and small fixes for one brochure site.

## What's included each month?

- Updates to the framework, plugins and libraries
- Security scans and SSL renewal
- Backups, checked by restoring them
- Uptime monitoring with alerts
- Small changes and bug fixes, up to an agreed number of hours

Every quarter you get a short written health check.

## What happens if you skip maintenance?

Nothing, for a while. Then a plugin with a known hole gets exploited, or a form stops sending and nobody notices for a month. Emergency repairs cost more than the plan would have.

## Can you maintain something you didn't build?

Yes, after a review. We need to see the code and hosting first so we know what we're taking on. We also list your domains, accounts and expiry dates, and that list is yours to keep.
''',
 includes=['Monthly dependency and security updates', 'Uptime and performance monitoring', 'SSL certificate renewal', 'Database backups and integrity checks', 'Bug fixes and small content changes (monthly hours included)', 'Quarterly health check report', 'Priority response SLA for critical issues', 'Asset register and documentation'],
 faq=[
  ('Do unused hours roll over?', "That depends on the plan. We write it into the contract, along with response times, so there's no doubt later."),
  ('How quickly do you respond to problems?', "Each plan states a response time by severity. A site that's down comes before a typo."),
  ('Can I cancel?', 'Yes, on the notice period in your contract. You keep every account, backup and document.'),
 ],
 related=['hosting-domain-management', 'website-design-development', '24-7-technical-support', 'dedicated-account-management'],
),
dict(
 slug='24-7-technical-support',
 cat='Support & Consulting',
 icon='ph-phone',
 name='24/7 Technical Support',
 title='24/7 Technical Support and Monitoring | QivaLabs',
 desc='24/7 technical support from $299 a month: round-the-clock monitoring, on-call engineers and written response times for websites, apps and servers.',
 h1='24/7 Technical Support Services',
 tagline="An engineer on call, day or night, for the systems your business can't run without.",
 card="An engineer on call, day or night, for the systems your business can't run without.",
 keywords=['24/7 technical support services', 'managed it support services', 'server monitoring services', 'on call support services', 'website monitoring services'],
 starts='round-the-clock monitoring and on-call cover for one system, with a P1 response SLA',
 drivers='The number of systems covered, response time targets, systems built by other vendors, and monthly reporting.',
 body='''
24/7 technical support means somebody is watching your systems and can act at any hour. Our starting price covers one system, with monitoring and on-call cover under an agreed response time for critical faults.

## Who needs support around the clock?

Businesses that lose money at night: online stores, booking platforms, and companies with customers in several time zones. If your system is only used in office hours, a [maintenance plan](/services/maintenance-amc) is cheaper and probably enough.

## What happens when something breaks?

Monitoring notices first and alerts the engineer on call. The fault gets a grade, P1 to P3, by how badly it affects you, and each grade has a target response and fix time. You're told what's going on while it's being fixed.

Afterwards you get a short report with the cause, the fix and what we changed so it doesn't happen again.

## How do we reach you?

On WhatsApp or by phone, at any hour. You speak to an engineer, who can start work on the fault.
''',
 includes=['Always-on uptime and health monitoring', 'Automatic alerts on every critical metric', 'Written incident procedure with P1/P2/P3 SLAs', 'On-call engineer on WhatsApp or phone', 'Root-cause report after each incident', 'Monthly incident summary and trends', 'Preventive maintenance', 'Escalation to senior engineers for P1 incidents'],
 faq=[
  ('Do you support systems another company built?', "Yes, once we've had time to learn them. We review the code, the hosting and the documentation before cover begins."),
  ('What do you monitor?', 'Uptime from several locations, error rates, database response, SSL expiry and server load.'),
  ('Is every problem fixed within a set time?', 'Response times are guaranteed in the contract. Fix times are targets, because some faults depend on a third party such as your payment provider.'),
 ],
 related=['maintenance-amc', 'dedicated-account-management', 'hosting-domain-management', 'devops-infrastructure'],
),
dict(
 slug='dedicated-account-management',
 cat='Support & Consulting',
 icon='ph-handshake',
 name='Dedicated Account Manager',
 title='Dedicated Account Manager for Software Projects | QivaLabs',
 desc='A named account manager from $400 a month: one contact for all your software work, weekly updates, monthly reviews and early warning of problems.',
 h1='Dedicated Account Management',
 tagline='One person who knows your systems, runs the work and tells you where things stand.',
 card='One person who knows your systems, runs the work and tells you where things stand.',
 keywords=['dedicated account manager', 'software project management services', 'outsourced project management', 'technology partner', 'it account management'],
 starts='a named account manager, a weekly status update and a monthly review meeting',
 drivers='How many projects and teams are involved and how often you want updates and meetings.',
 body='''
A dedicated account manager is your single contact for everything we do for you. Our starting price covers a named person, a weekly written update and a monthly review meeting.

## When does it make sense?

When there's more than one thing going on. A site under maintenance, an app in development and a migration being planned can involve several specialists. You talk to one person, who deals with the rest.

## What do they do all week?

They take your requests, turn them into clear tasks, follow the work and tell you if something will be late. You never need to write a technical spec.

They also keep an eye on what you may not be thinking about, such as a domain about to expire or a page that gets slower each month.

## What happens in the monthly review?

You look at what was delivered, what's next and what it will cost. If priorities have changed, that's the time to move things around.
''',
 includes=['Named account manager for all QivaLabs work', 'One contact for requests and escalations', 'Weekly status update by email or call', 'Delivery coordination across specialist teams', 'Monthly account review meeting', 'Early warning on risks', 'Help writing briefs and scoping', 'Input on your technology roadmap'],
 faq=[
  ('Is this included in a normal project?', 'Every project has a contact person. A dedicated manager is for clients with several projects or ongoing work.'),
  ('Will it be the same person each time?', "Yes. If they're away, somebody who has been briefed covers for them."),
  ('Can they work in our tools?', 'Yes. They can use your Jira, Linear, Slack or email, and join your calls.'),
 ],
 related=['maintenance-amc', 'it-consulting', 'customer-support-services', '24-7-technical-support'],
),
dict(
 slug='it-consulting',
 cat='Support & Consulting',
 icon='ph-chat-circle-dots',
 name='IT Consulting',
 title='IT Consulting Services and Fractional CTO | QivaLabs',
 desc='IT consulting from $500: technology and architecture reviews, vendor selection and fractional CTO advice for startups and small businesses.',
 h1='IT Consulting Services',
 tagline='A second opinion before you pay for a platform, a vendor or a rebuild.',
 card='A second opinion before you pay for a platform, a vendor or a rebuild.',
 keywords=['it consulting services', 'it consulting for small business', 'fractional cto services', 'software architecture review', 'technology consulting services'],
 starts='a technology or architecture review with a written report and recommendations',
 drivers='The size of your systems, a full digital transformation roadmap, running an RFP, and ongoing fractional CTO time.',
 body='''
IT consulting is paid advice on technology decisions. Our starting price covers a review of your technology or architecture, with a written report and recommendations you can take to any supplier.

## What can we help you decide?

- Whether to build, buy or leave things as they are
- Whether your current system can handle where you're going
- Which vendor or tool to choose

We also build software, so ask us about conflicts of interest. The report is yours, and you're free to have somebody else do the work.

## What does an architecture review look at?

How the system is put together, where it's fragile, what slows development down and what will break first as you grow. You get a list with the quick wins at the top and the expensive items explained in plain language.

## What is a fractional CTO?

A senior technical person who works for you a few hours a week. It suits startups that need someone to hire developers, check estimates and set direction before they can afford a full-time CTO.
''',
 includes=['Digital transformation strategy and roadmap', 'Architecture review and recommendations', 'Technology stack assessment', 'Vendor selection and RFP management', 'Platform evaluation and proof-of-concept oversight', 'IT budget planning and cost reduction', 'IT governance and policies', 'Fractional CTO advice for startups and SMEs'],
 faq=[
  ('Can you check a quote from another agency?', "Yes. We look at the scope, the price and what's missing, and tell you which questions to ask them."),
  ('Will you help run a vendor selection?', 'Yes. We write the requirements, score the replies, call references and sit in on demos.'),
  ('How long does a review take?', 'It depends on how many systems you have. We agree the scope and delivery date in the quote.'),
 ],
 related=['cloud-solutions-migration', 'cybersecurity-solutions', 'custom-software-development', 'devops-infrastructure'],
),
dict(
 slug='technical-documentation-training',
 cat='Support & Consulting',
 icon='ph-file-text',
 name='Documentation and Training',
 title='Technical Documentation Services and Training | QivaLabs',
 desc='Technical documentation from $600: API docs, user manuals, SOPs, video walkthroughs and team training, delivered in formats you can edit yourself.',
 h1='Technical Documentation and Training Services',
 tagline="Manuals, API docs and training, so your systems don't depend on one person's memory.",
 card="Manuals, API docs and training, so your systems don't depend on one person's memory.",
 keywords=['technical documentation services', 'technical writing services', 'api documentation services', 'user manual writing', 'sop writing services'],
 starts='a user manual or admin guide for one system, plus one training session',
 drivers='The number of systems and audiences, API documentation, video walkthroughs and how many training sessions you need.',
 body='''
Technical documentation explains how a system works to the people who use, run or change it. Our starting price covers a user manual or admin guide for one system, plus one training session.

## What should you document first?

Whatever only one person knows. If the developer who set up your server left tomorrow, what would you be unable to do? Start there.

## Which kinds of documents do you write?

For developers, we write API references in OpenAPI format, handover notes and the reasons behind major design choices. For everybody else, there are user manuals, step-by-step procedures (SOPs), short videos and help-centre articles.

They come in Word, Notion or Confluence so your team can keep them current. A PDF is out of date the first time something changes.

## How does training work?

We train on your own system with your own tasks. Sessions run online or in person, and we can teach one person on your side to train new staff.
''',
 includes=['API documentation (OpenAPI/Swagger)', 'Architecture and developer handover docs', 'User manuals and how-to guides', 'Standard operating procedures (SOPs)', 'Video walkthroughs', 'Internal wiki content', 'Admin and operations guides', 'Team training (online or in person)'],
 faq=[
  ("Can you document software you didn't build?", 'Yes. We need access to the system and a few hours with someone who knows it.'),
  ('Do you write in languages other than English?', 'We write in English and Hindi. For other languages, we prepare the text so a translator can work from it.'),
  ('Who keeps the documents up to date?', 'Your team can, since everything is editable. We can also update them as part of a [maintenance plan](/services/maintenance-amc).'),
 ],
 related=['custom-software-development', 'it-consulting', 'maintenance-amc', 'dedicated-account-management'],
),
dict(
 slug='customer-support-services',
 cat='Support & Consulting',
 icon='ph-chats-circle',
 name='Customer Support Setup',
 title='Helpdesk Setup: Zendesk, Freshdesk, Live Chat | QivaLabs',
 desc='Customer support setup from $800: Freshdesk, Zoho Desk or Zendesk, live chat and WhatsApp in one inbox, with reply templates and agent training.',
 h1='Helpdesk and Customer Support Setup',
 tagline='Email, chat, phone and WhatsApp in one place, so no customer message gets lost.',
 card='Email, chat, phone and WhatsApp in one place, so no customer message gets lost.',
 keywords=['helpdesk setup services', 'zendesk implementation', 'freshdesk implementation', 'live chat setup', 'customer support software setup'],
 starts='a helpdesk on Freshdesk, Zoho Desk or Zendesk with ticket categories, SLA rules and reply templates',
 drivers='The number of channels (chat, email, phone, WhatsApp), chatbot flows, CRM integration and agent training.',
 body='''
A helpdesk puts every customer message in one place and shows who is dealing with it. Our starting price covers Freshdesk, Zoho Desk or Zendesk, with ticket categories, response rules and reply templates. Your own team answers the customers.

## Which helpdesk should you pick?

Zoho Desk makes sense if you already use Zoho. Freshdesk is quick to learn and suits smaller teams. Zendesk has the widest set of options and costs more. We'd rather you try two for a week than take our word for it.

## Which channels should you offer?

The ones your customers already use. Email is the minimum. Add WhatsApp if they message you there now, and live chat only if somebody will be there to reply. A chat box nobody answers does more harm than none.

## How do you cut the number of questions?

We look at what people ask most and write answers for a help centre. A [chatbot](/services/ai-integrated-automation) can deal with order status and opening hours, and pass the rest to a person with the conversation attached.
''',
 includes=['Helpdesk setup (Freshdesk, Zoho Desk, Zendesk)', 'Live chat with chatbot flows', 'Email ticketing and SLA rules', 'WhatsApp Business API integration', 'Phone system and call routing', 'Knowledge base and FAQ structure', 'Support process and escalation design', 'Agent training and quality reviews'],
 faq=[
  ('Do you answer the customers for us?', 'No. We set up the tools and the process and train your team to run them.'),
  ("Can agents see a customer's orders?", 'Yes. We connect the helpdesk to your store or CRM, so order history shows beside the message.'),
  ('Can we move old tickets across?', 'Usually. Most helpdesks can import from each other, and we test a small batch before moving the rest.'),
 ],
 related=['crm-erp-solutions', 'ai-integrated-automation', 'dedicated-account-management', '24-7-technical-support'],
),
]

# Specialist pages: a closer look at one part of a service above. They are not
# counted in the 31 services and take their price from `price_as`.
SPECIALIST = [
dict(
 slug='shopify-development',
 price_as='ecommerce-solutions',
 cat='Digital & Marketing',
 icon='ph-storefront',
 name='Shopify Development',
 noun='a Shopify store',
 title='Shopify Development Company for US and UK Stores | QivaLabs',
 desc='Shopify development from $2,500 by a registered Shopify Partner: theme setup, custom design, apps and launch. Fixed quote in 48 hours. You own the store.',
 h1='Shopify Development Company',
 tagline='We design, build and launch Shopify stores as a registered Shopify Partner, at a price fixed before work starts.',
 card='We design, build and launch Shopify stores as a registered Shopify Partner, at a price fixed before work starts.',
 keywords=['shopify development company', 'shopify developer', 'shopify store development', 'hire shopify developer', 'shopify store cost'],
 starts='a Shopify store on a premium theme, set up with your products, payments, shipping and taxes',
 drivers='A custom theme or headless build, the size of the catalogue, product options, integrations with your ERP or courier, multiple currencies and marketplace syncs.',
 body='''
Shopify development means setting up, designing and extending an online store on Shopify, including payments, shipping, tax and apps. Our starting price covers a store on a premium theme, set up with your products and ready to sell.

## What does the starting price include?

Theme setup, your products, payments, shipping and taxes. Many brands launch with that. A custom theme, a large catalogue or a link to your ERP costs more, and your quote lists each one separately.

You pay Shopify's plan, any paid apps and card fees directly.

## Which Shopify build do you need?

| Build | Choose it when | What to know |
|---|---|---|
| Premium theme | You want to launch soon and your products are easy to show | Lowest cost, and your team can edit it |
| Custom theme | Your brand or product pages need a layout no theme has | More design and testing time |
| Headless storefront | You want a custom front end with Shopify's checkout and admin | Highest cost, and changes need a developer |

Start with a premium theme unless you have a clear reason not to. For plan fees and a first-year budget, read [how much a Shopify store costs in 2026](/blog/shopify-store-cost-2026).

## Is Shopify better than WooCommerce?

For most brands it's simpler, because the subscription covers hosting, security updates and checkout. WooCommerce runs on WordPress and gives you more control, but somebody has to look after it. We build on both.

## How do you set up a store for your country?

US stores need sales tax and usually cards, PayPal and Apple Pay. UK and EU stores need VAT, and prices in pounds or euros. If you sell in several countries, one store can show each shopper their own currency.
''',
 includes=['Theme setup or custom theme design', 'Products, variants and collections', 'Payments, shipping and tax setup', 'Multi-currency checkout', 'App selection and integration', 'ERP, courier and marketplace links', 'Abandoned-cart recovery and email capture', 'Mobile testing and launch'],
 faq=[
  ('Who owns the Shopify store?', 'You do. The store account, domain, theme code and content are in your name, and all code and IP we write are assigned to you.'),
  ('Is QivaLabs an official Shopify Partner?', 'Yes. QivaLabs LLP is a registered Shopify Partner, which lets us build and launch stores for client businesses.'),
  ('Can you move my store to Shopify from another platform?', 'Yes. We move products, customers and orders, and redirect your old page addresses so you keep your search traffic.'),
 ],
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
