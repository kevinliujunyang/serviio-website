# Serviio pricing cards implementation plan

Goal: Replace the bilingual homepage's single phone-pricing panel with six tall, horizontally scrollable pricing cards in the existing purple/indigo Serviio theme.

Scope: Phone Assistant and Digital Acceleration at 2%; AI Business at $199 annually / $249 monthly; Business Pro at $399 / $499; White Glove from $1,499 with a disabled Coming soon action; Custom with negotiated volume/integration/service terms. Preserve the latest agreed feature assignments and basic-versus-managed CRM distinction. Availability must be confirmed before activation.

- [x] Generate static English and Chinese card markup from maintained pricing content. Keep the existing #pricing anchor and contact form.
- [x] Add scoped responsive CSS and progressive JS for billing, scroll navigation and plan inquiry context. All cards and annual prices remain readable without JS.
- [x] Update nearby all-products/no-monthly-fee and cancellation copy that conflicts with annual subscriptions, including FAQ structured data.
- [x] Check build packaging includes new assets; run SEO and HTTP checks. Exercise billing, carousel, disabled White Glove and contact prefill in browser; inspect narrow layout.
- [x] Show local preview. No production deployment or push until the user authorizes the concrete release.

Implementation: Work in the existing checkout, touching only pricing-related files. Existing unrelated modified/untracked files remain untouched. No accounts, payments, external submissions or paid calls are involved. Custom terms are quoted, not copied as guaranteed support commitments from Maple.

## Verification

- English desktop: six cards, annual amounts $199/$399, monthly amounts $249/$499; Previous/Next exposes plans 1-3 and 4-6.
- English and Chinese at 390px: no document horizontal overflow; internal carousel navigates cards; Chinese billing switch updates prices.
- White Glove action disabled and labeled Coming soon. Custom contact action and AI Business action preserve the selected plan without submission; AI Business selects Both products.
- 139-page SEO validation passes; 433 JSON-LD blocks, 414 hreflang alternates and internal links valid.
- Build packaging: 160 public files, including both pricing assets and both homepage sections. New assets supplied explicitly to the existing build function while untracked; they must be included in the release commit before the standard production build. No private source/docs included.
- Existing anchor/form marker tests and HTTP smoke over all 139 public URLs pass. No forms submitted.
- Screenshots: screenshots/pricing-20261121/pricing-main.jpg and pricing-more.jpg.
- Local preview: http://127.0.0.1:8796/#pricing . Production publication authorized by the user on November 21, 2026; release verification in progress.

## Updating the pricing content

Edit scripts/render-pricing.py, then run python3 scripts/render-pricing.py to regenerate both homepage sections. Pricing styles and browser behavior live in assets/css/pricing.css and assets/js/pricing.js. Contact routing uses the existing form, with pricing_plan and pricing_billing context fields. Future pricing edits must keep feature inheritance and English/Chinese content consistent.

## Package hierarchy refinement

Each bundle now renders an Already included block once and a separate Added in this plan list. Included rows use smaller muted checkmarks; additions use semibold text with circular plus markers. Redundant Everything in X plus headings were removed from the content source. Custom redundant introductory/volume bullets were removed; its pricing caption retains volume terms. English and Chinese cards checked for duplicate rows; none found. At 390px, document width remains 390px.
