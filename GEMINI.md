# User Permanent UI/UX Design System & Coding Preferences

> **Workspace Rules for:** ThreadCraft 3D Studio & Frontend Components  
> **Aesthetic:** Swiss / Nordic Minimalist & Architectural  

Whenever creating, modifying, or reviewing HTML, CSS, JavaScript, or frontend components in this project, strictly follow these core rules:

---

## 1. Typography Hierarchy
- **Headings (H1, H2, H3), Navbar Links & Primary Action Buttons:**
  - Font: **`NOHEMI`** (Variable sans-serif).
  - Transform: **`uppercase`** (All-caps).
  - Weight: **Bold / Black (700-900)**.
  - Tracking: Tight letter-spacing (`letter-spacing: -0.02em` or `letter-spacing: 0.05em` on CTAs).
  - **Crucial Metric Rule (`line-height: 1em`):** Whenever `NOHEMI` is used in capital letters (all-caps `uppercase`), strictly apply **`line-height: 1em;`** (or `line-height: 1;`) on buttons, badges, chips, and labels. Standard line-height includes descender metrics that push the baseline down; `1em` ensures perfectly symmetrical top and bottom optical padding.
  - Aesthetic: Sharp, architectural, punchy editorial feel.
- **Body Text, Labels, Form Inputs, Paragraphs & Metadata:**
  - Font: **`Inter`** (from Google Fonts) or **`Andika`** (for reading flows).
  - Weight: Regular (400) / Medium (500) / Semi-Bold (600).
  - Transform: Normal sentence casing.
  - Aesthetic: Clean, crisp, neutral, maximum legibility.
- **Strict Anti-AI-Slop Rule:**
  - Never use generic rounded bubble fonts, decorative cursives, or unstyled system fallbacks.

---

## 2. Border Radius Standard
- **The Golden Rule:** **`border-radius: 4px;`**.
- **Apply `4px` to:**
  - All action buttons (primary, secondary, ghost, icon)
  - Cards, panels, drawers, modals, dropdowns
  - Form inputs, textareas, search bars, selects
  - Badges, chips, tags, thumbnails, image frames
- **Strict Prohibition:**
  - ❌ **No bubble/pill shapes**: Avoid 12px, 16px, or 9999px (pill) border-radius for structural containers or primary CTAs.
  - Corners must remain sharp, modern, and architectural.

---

## 3. Borders & Dividers ("Border Kom Use Korba")
- **Minimal Borders:** Do not box every single UI element inside heavy 1px solid borders.
- **Hierarchy via Whitespace & Surface Contrast:** Use subtle surface tone differences (e.g. `#FFFFFF` cards on `#F8FAFC` background) and soft shadows (`box-shadow: 0 1px 3px rgba(0,0,0,0.05)`) instead of rigid borders.
- **Clean Navbars:** Avoid heavy `border-bottom` divider lines under headers/navbars. Headers should float seamlessly with the page layout.
- **Dividers:** Prefer vertical spacing/margins over heavy horizontal `<hr>` rules.

---

## 4. Color Palette & Contrast
- **Official Palette 1 (Signature Triad):**
  - **`#2B2D42`** (Deep Space Slate / Dark Navy Charcoal): Primary Dark Canvas, Main Headings, and High-contrast dark surfaces.
  - **`#EF233C`** (Signature Crimson Red): Primary High-Visibility Accent, Active Triggers, Primary Action Buttons (CTAs), and Active Highlights.
  - **`#EDF2F4`** (Cool Crisp Off-White): Canvas / Light Background / Cards / High-contrast Surface.
- **Base Canvas:**
  - Crisp Light Canvas: `#EDF2F4` / `#FFFFFF`
  - Deep Dark Charcoal / Slate: `#2B2D42` / `#0B0F19`
- **Accent Hierarchy:**
  - **1 Primary Accent:** Signature high-visibility brand tint (`#EF233C` in Palette 1) for primary action triggers and active states.
  - **1 Secondary Accent:** Muted supporting neutral (e.g. Slate `#8D99AE` or Cool Gray `#E2E8F0`) for badges or inactive tags.
- **High Contrast:** Ensure text is always crisp and readable (WCAG AAA standard). Dark backgrounds get pure white / `#EDF2F4` text; light backgrounds get deep `#2B2D42` text.

---

## 5. Buttons & Interactive States
- **Primary Action Button:**
  - Solid Primary Accent background.
  - High-contrast pure white text, **bold all-caps NOHEMI**, with **`line-height: 1em;`**.
  - `border-radius: 4px;`.
  - **Generous 4-Sided Padding:** Provide spacious internal breathing room on all 4 sides (e.g. `16px 28px` for primary CTAs; `8px 16px` for compact buttons/chips) so labels never look cramped.
  - Hover: Smooth brightness transition (`filter: brightness(1.08)`) with zero layout shift, zero jitter, and no pixel-jumping.
- **Secondary / Ghost Button:**
  - Transparent or soft neutral fill (`#F1F5F9`), subtle border, dark neutral text, generous padding, `border-radius: 4px;`.
- **Form Inputs:**
  - `border-radius: 4px;`, clean internal padding, subtle 1px border, non-jumping focus ring (`outline: none; box-shadow: 0 0 0 2px rgba(...)`).

---

## 6. Strict 4X ($4 \times n$) Spacing & Typography Grid System
- **Strict 4X Standard:** All font sizes, paddings, margins, and gaps must strictly be multiples of **4px** ($4 \times n$).
  - **Permitted Font Sizes:** `12px`, `16px`, `20px`, `24px`, `28px`, `32px`. (Never use odd or arbitrary sizes like `10px`, `11px`, `13px`, `14px`, `18px`, `22px`).
  - **Permitted Padding & Spacing:** `4px`, `8px`, `12px`, `16px`, `20px`, `24px`, `28px`, `32px`. (Never use `6px`, `10px`, `14px`, `18px`, `22px`).
  - **Button Vertical Centering:** Buttons must use `display: inline-flex; align-items: center; justify-content: center; line-height: 1em;` with equal top-and-bottom padding so text is optical dead-center.

---

## 7. Layout & Engineering Philosophy
- **Aesthetic:** Swiss / Nordic minimalism — generous whitespace, purposeful grid alignment, balanced padding.
- **Pure Tech Stack (Strict):**
  - **Zero Tailwind CSS / Zero Frameworks**: Strictly do not use or mention Tailwind CSS. 
  - **Native Vanilla CSS3**: Semantic HTML5, CSS Variables, Flexbox, and CSS Grid.
  - **Vanilla JavaScript (ES6+)**: Zero unnecessary framework dependencies.
