# 2026-11-15: Article formatting, excerpt and service banners

## Request
- Admin rich-text formatting (bold, font sizes, font-family, headings and lists) did not carry over correctly to published articles.
- Article summaries were absent from their detail pages.
- Each service detail page needed its own admin-managed banner image and upload dimensions displayed.

## Findings and implementation
- Removed a public article CSS rule that overwrote font-family styles with important inheritance; added explicit published-content styling for preflight-reset headings, lists, emphasis and legacy font-size attributes emitted by the editor.
- Displayed localized article excerpt in the article header when present.
- Added optional ServiceItem.bannerImage to types, persistent server-side create/update handling, and independent ImageUploadField in admin > Services. Form displays the intended 1920 x 720 px / 8:3 size and central safe area guidance.
- Detail page uses bannerImage, else previous local fallback. Social metadata uses this image.
- Made /services and /services/[slug] dynamic and removed service generateStaticParams, which continued pre-generating detail pages despite force-dynamic.
- Existing cover image is independent; blank banner preserves previous fallback.

## Verification
- git diff --check: passed.
- npx tsc --noEmit: passed.
- pnpm build: passed (Next 14.2.35); route table dynamic for /services and /services/[slug].
- Temporary local production server /articles/benefits-of-double-glazed-windows and /services/aluminum-windows-doors: both HTTP 200.
- Playwright headless Chromium: excerpt visible, b computed weight 700, font[size=5] computed 24px, Tahoma family preserved.
- Local runtime JSON service banner changed from /projects/proj-44.webp to /projects/proj-12.webp; both appeared immediately in PageHero background-image without rebuild. Original JSON restored, identical SHA-256.
- /api/health returned 503 locally (deployment environment config absent), though pages returned 200.
- Not tested: authenticated upload via real admin browser; reused unchanged shared ImageUploadField.

## Caveats
- 1920 x 720 px is displayed as required intended resolution, not an enforced pixel validation. Responsive banners are cropped on narrow screens.
- Unsupported locally installed fonts (e.g. IRANYekan, B Titr) can still fall back for site visitors; Vazirmatn/Lalezar are shipped via next/font.
- Must verify deployment success before claiming this is live.
