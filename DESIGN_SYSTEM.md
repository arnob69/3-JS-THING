# 📐 UI/UX Design System Specification

> **Project:** ThreadCraft 3D Studio & Client Projects  
> **Aesthetic:** Swiss / Nordic Minimalist & Architectural  
> **Tech Scope:** Vanilla HTML5, Pure Modern CSS3, Vanilla JavaScript, WebGL  

---

## 1. Typography System

| Role | Font Family | Weight | Case / Transform | Tracking / Letter Spacing | Usage Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Headings & Hero** | `NOHEMI`, sans-serif | Bold (700) / Black (900) | `uppercase` | `-0.02em` | Punchy, architectural, high impact |
| **Primary Buttons & CTAs** | `NOHEMI`, sans-serif | Bold (700) | `uppercase` | `0.05em` | `line-height: 1em;` required for equal vertical padding |
| **Nav Links & Tabs** | `NOHEMI`, sans-serif | Semi-Bold (600) | `uppercase` | `0.04em` | `line-height: 1em;` on all-caps buttons & chips |
| **Body & Paragraphs** | `Inter`, sans-serif | Regular (400) | Normal | Normal | Clean, highly legible optical kerning |
| **Secondary & Captions** | `Inter`, sans-serif | Medium (500) | Normal | `0.01em` | Specifications, prices, metadata |
| **Alternative Body** | `Andika`, sans-serif | Regular (400) | Normal | Normal | For designated reading flows |

> [!IMPORTANT]
> **Strict Anti-AI-Slop Rule**: Never use generic rounded bubble fonts, decorative cursives, or inconsistent font combinations. Headings must always remain bold, all-caps architectural NOHEMI, and body copy must remain clean, neutral Inter.

---

## 2. Border Radius Standard

```css
/* Universal Base Radius */
:root {
  --radius-base: 4px;
}
```

- **All Components**: **`border-radius: 4px;`** across:
  - Action buttons (Primary, Secondary, Icon buttons)
  - Cards, panels, drawers, and modal containers
  - Input fields, textareas, and select boxes
  - Garment size chips, color swatches, and badge items
- **Prohibited Shapes**:
  - ❌ `12px` / `16px`
  - ❌ `9999px` (bubble/pill buttons or containers)

---

## 3. Border & Divider Philosophy ("Border Kom Use Korba")

- **Minimal Borders**: Avoid boxing every element in 1px hard borders.
- **Elevation & Contrast**: Use subtle surface tone differences (e.g., `#F8FAFC` background with `#FFFFFF` cards) and soft shadows (`box-shadow: 0 1px 3px rgba(0,0,0,0.05)`) instead of rigid borders.
- **Clean Navbars**: Avoid heavy divider lines under the top navbar. Headers should float seamlessly with the viewport.
- **Dividers**: When dividing content, prefer vertical whitespace (`margin`/`padding`) over visible horizontal rule lines (`<hr>`).

---

## 4. Color Palette & Contrast Hierarchy

### Official Palette 1: Signature Swiss Triad
```css
:root {
  --color-slate-dark:   #2B2D42; /* Deep Space Slate / Main Headings & Dark Surfaces */
  --color-accent-red:   #EF233C; /* Signature Crimson Red / Primary CTAs & Active Triggers */
  --color-canvas-light: #EDF2F4; /* Cool Crisp Off-White / Light Canvas & Neutral Surfaces */
  --color-neutral-mid:  #8D99AE; /* Muted Secondary Neutral / Inactive Tags & Subtitles */
}
```

```
Palette 1 Surface Distribution:
  ├── Canvas / Background:  #EDF2F4 (Cool Crisp Off-White) or #2B2D42 (Deep Slate Dark Mode)
  ├── Cards & Panels:       #FFFFFF or #2B2D42
  ├── Primary Action CTA:   #EF233C (Signature Crimson Accent)
  └── Text Hierarchy:       #2B2D42 on light surfaces / #EDF2F4 or #FFFFFF on dark surfaces
```

- **Strict Palette Rule**: Stick to high-contrast surfaces, plus **exactly 1 signature Primary accent** (`#EF233C`) and **1 subtle Secondary tone** (`#8D99AE` / `#64748B`).
- **Dynamic Garment Contrast**:
  - Dark garments (Black, Navy, Slate, Forest, Purple) $\rightarrow$ Text & emblems render in **Pure White (`#FFFFFF`) / `#EDF2F4`**.
  - Light garments (White, Peach, Heather Gray) $\rightarrow$ Text & emblems render in **Deep Charcoal / `#2B2D42`**.

---

## 5. Buttons & Interactive States

```css
/* Signature Primary Button Specification */
.btn-primary {
  font-family: 'Nohemi', sans-serif;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  line-height: 1em; /* Critical for symmetrical top/bottom spacing on all-caps Nohemi */
  border-radius: 4px;
  background-color: var(--color-primary);
  color: #ffffff;
  padding: 1rem 1.75rem; /* Generous 4-sided internal breathing room */
  transition: filter 0.15s ease, transform 0.15s ease;
}

.btn-primary:hover {
  filter: brightness(1.08);
}

.btn-primary:active {
  transform: scale(0.99);
}
```

- **All-Caps Metric Rule**: Whenever `Nohemi` is used in uppercase on any button, badge, or chip, always set **`line-height: 1em;`** (or `line-height: 1;`) with `display: inline-flex; align-items: center; justify-content: center;` to prevent font descender metric offset and ensure strictly equal top and bottom optical padding.
- **Generous 4-Sided Padding**: Provide balanced, spacious padding on all 4 sides so buttons never look tight or suffocated.
- **Hover Stability**: Hover states must not cause layout shift, border-width popping, or jitter. Use brightness filters or opacity shifts.

---

## 6. Strict 4X ($4 \times n$) Spacing & Typography Grid System

> **Golden Rule of Metrics:** Every font size, padding, margin, and gap value must strictly be a multiple of **4px** ($4 \times n$).

| Metric | Permitted Multiples of 4px | Prohibited Arbitrary Values |
| :--- | :--- | :--- |
| **Font Sizes** | `12px`, `16px`, `20px`, `24px`, `28px`, `32px` | ❌ `10px`, `11px`, `13px`, `14px`, `15px`, `18px`, `22px` |
| **Padding** | `4px`, `8px`, `12px`, `16px`, `20px`, `24px`, `28px`, `32px` | ❌ `5px`, `6px`, `7px`, `9px`, `10px`, `14px`, `18px` |
| **Margins & Gaps** | `4px`, `8px`, `12px`, `16px`, `20px`, `24px` | ❌ `6px`, `10px`, `14px`, `22px` |
| **Border Radius** | **Universal `4px`** | ❌ `2px`, `6px`, `8px`, `12px`, `16px`, `9999px` |

---

## 7. Layout & Engineering Philosophy

- **Nordic / Swiss Aesthetic**: Spacious, purposeful padding, consistent 4px / 8px / 12px / 16px / 24px spacing scales.
- **Pure Tech Stack (Strict)**: 
  - **No CSS Frameworks**: Strictly zero Tailwind CSS, zero Bootstrap, and zero utility-class bloat.
  - **Clean Vanilla Web Standards**: Semantic HTML5, native CSS3 (CSS Variables, Flexbox, Grid), and Vanilla JavaScript (ES6+).
