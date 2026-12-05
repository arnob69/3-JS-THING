# ThreadCraft 3D — Interactive 3D Apparel Configurator Studio

An interactive, high-performance **3D Clothing & Apparel Configurator** built for modern web browsers using WebGL, Vanilla CSS3, and client-side PBR decal rendering. Designed as a standalone fashion-tech portfolio project, ready to plug into a **Django REST Framework** backend.

---

## 🌟 Key Features

- **6 Realistic 3D Garment Models**: Seamless real-time switching between T-Shirt, Sweatshirt, Hoodie, Zipper Hoodie, Sweatpants, and Shorts with realistic fabric drape, seams, and folds.
- **11 PBR Fabric Colors**: Instant color swapping with dynamic contrast calculation (auto-inverts text and artwork for dark/light garments).
- **Multi-Zone Decal & Emblem Baker**:
  - **Left & Right Chest**: Custom embroidery text (with color picker), country flag patches (🇩🇰, 🇸🇪, 🇳🇴, 🇪🇺), or university/club emblem badges.
  - **Sleeve Area**: Custom embroidery nickname/number (e.g. `444`).
  - **Back Area**: Full-scale back graphic artwork, custom graduation/team banner (e.g. `HELLOW!!`), and dual-column 24-member roster list.
- **Cinematic Camera Focus Presets**: Smooth focus view gliding to Front, Back, Left Chest, Right Chest, and Sleeve angles, plus 360° auto-rotation.
- **1200×1200px Studio Snapshot Exporter**: Instant client-side capture generating high-resolution presentation cards with studio lighting, floor shadow, brand watermark, and order specifications.
- **100% Unbranded & Lightweight**: Fully independent vector SVG branding (`< 1.5 KB`), zero third-party branding or tracking.

---

## 📂 Project Architecture

```
3D_THING/
├── index.html          # Main Configurator Single-Page App (UI + Canvas Baker + State)
├── viewer.html         # WebGL 3D Viewport Engine with custom loading screen
├── server.js           # Lightweight static development server (Node.js)
├── package.json        # Project metadata and run scripts
├── test_suite.py       # Full automated Selenium test suite (20/20 checks)
├── logo.svg            # Vector Brand Logo (Light navbar)
├── logo-white.svg      # Vector Brand Logo (Dark mode & Studio Export Watermark)
├── favicon.svg         # Crisp Vector Browser Tab Icon
└── assets/             # Garment rail thumbnails, back designs, and badges
    ├── 1-COZnzVrn.png  # T-Shirt Thumbnail
    ├── 2-DkTO5HSK.png  # Sweatshirt Thumbnail
    ├── 3-AoMf4lBT.png  # Hoodie Thumbnail
    ├── 4-B_h-9XQM.png  # Zipper Hoodie Thumbnail
    ├── 5-DYcDMiJu.png  # Sweatpants Thumbnail
    ├── 6-Dt_ml66A.png  # Shorts Thumbnail
    ├── back-design-1.png # High-res Back Graphic
    ├── badge-1.png     # Emblem Option 1
    └── badge-2.png     # Emblem Option 2
```

---

## 🚀 Getting Started

### 1. Run the Development Server
```bash
npm start
# or: node server.js
```
Open **[http://localhost:3000](http://localhost:3000)** in any modern browser (Chrome, Edge, Firefox, Brave, Safari).

### 2. Run Automated Verification Tests
A complete automated Selenium test suite is included to verify all cross-switching, decal baking, camera pivots, and snapshot exports:
```bash
python test_suite.py
```

---

## 🔌 Django Backend Integration Guide

The frontend is pre-configured with a pluggable API layer (`DJANGO_CONFIG` in `index.html`). When clicking **"Send Inquiry / Save Changes"**, the frontend sends a structured JSON payload to the Django REST endpoint (`POST /api/orders/`).

### Expected Order Payload
```json
{
  "application": "ThreadCraft 3D Studio Configurator",
  "orderDate": "2026-11-17T10:45:00.000Z",
  "garment": {
    "model": "HOODIE",
    "color": "Navy",
    "size": "L",
    "price": "349.00 DKK"
  },
  "customizations": {
    "leftChest": { "type": "logo", "logo": "badge-2" },
    "rightChest": { "type": "flag", "flag": "se" },
    "sleeveNickname": "444",
    "backBanner": "HELLOW!!",
    "classListIncluded": true,
    "classList": ["Frederik Lind", "Emma K.", "..."]
  }
}
```

### Ready-to-use Django Implementation

#### 1. `models.py`
```python
from django.db import models

class CustomOrder(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    garment_model = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    size = models.CharField(max_length=10)
    price = models.CharField(max_length=50)
    
    # Customization specifications
    left_chest = models.JSONField(default=dict)
    right_chest = models.JSONField(default=dict)
    sleeve_nickname = models.CharField(max_length=100, blank=True)
    back_banner = models.CharField(max_length=100, blank=True)
    class_list_included = models.BooleanField(default=False)
    class_list = models.JSONField(default=list)

    def __str__(self):
        return f"Order #{self.id} - {self.garment_model} ({self.color})"
```

#### 2. `serializers.py`
```python
from rest_framework import serializers
from .models import CustomOrder

class CustomOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomOrder
        fields = '__all__'

    def create(self, validated_data):
        # Extract frontend nested payload
        garment = self.initial_data.get('garment', {})
        custom = self.initial_data.get('customizations', {})
        
        return CustomOrder.objects.create(
            garment_model=garment.get('model', 'T-SHIRT'),
            color=garment.get('color', 'White'),
            size=garment.get('size', 'L'),
            price=garment.get('price', '199 DKK'),
            left_chest=custom.get('leftChest', {}),
            right_chest=custom.get('rightChest', {}),
            sleeve_nickname=custom.get('sleeveNickname', ''),
            back_banner=custom.get('backBanner', ''),
            class_list_included=custom.get('classListIncluded', False),
            class_list=custom.get('classList', [])
        )
```

#### 3. `views.py` & `urls.py`
```python
# views.py
from rest_framework import viewsets
from .models import CustomOrder
from .serializers import CustomOrderSerializer

class CustomOrderViewSet(viewsets.ModelViewSet):
    queryset = CustomOrder.objects.all().order_by('-created_at')
    serializer_class = CustomOrderSerializer

# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomOrderViewSet

router = DefaultRouter()
router.register(r'orders', CustomOrderViewSet, basename='order')

urlpatterns = [
    path('api/', include(router.urls)),
]
```

---

## 🎨 CSS Design System & UI/UX Guidelines

> A dedicated, in-depth specification is maintained at [DESIGN_SYSTEM.md](file:///d:/WORKS/3D_THING/DESIGN_SYSTEM.md).

This project strictly adheres to a signature **Swiss / Nordic Minimalist Design System**. All current and future UI components, pages, and interactive states must follow these foundational rules:

### 1. Typography Hierarchy
- **Headings, Navigation & Action CTAs**:
  - Font: **`NOHEMI`** (Variable sans-serif).
  - Weight: **Bold / Black (700-900)**.
  - Transform: **`uppercase`** (All-caps).
  - Tracking: Tight letter-spacing (`tracking-wide` or `-0.02em`).
  - Purpose: Gives headlines and buttons an architectural, confident, and punchy editorial feel.
- **Body, Labels, Paragraphs & Metadata**:
  - Font: **`Inter`** (Google Fonts) or **`Andika`**.
  - Weight: **Regular (400) / Medium (500) / Semi-Bold (600)**.
  - Purpose: Maximum legibility, neutral aesthetic, crisp optical kerning at small point sizes.
- **Golden Rule**: Strict avoidance of generic "AI Slop" typography (no default rounded fonts, generic system cursive, or uncontrolled font mixing).

### 2. Border Radius Standard
- **Universal Radius**: **`4px`** (`rounded-sm`).
- **Applied to**: All buttons, cards, modal dialogs, input fields, dropdown menus, and color swatches.
- **Strict Prohibition**: 
  - ❌ **No bubble/pill shapes**: Avoid `rounded-xl` (12px), `rounded-2xl` (16px), or `rounded-full` for structural containers or primary CTAs.
  - Retain sharp, modern, architectural corners across the entire viewport.

### 3. Borders & Dividers ("Border Kom Use Korba")
- **Minimalist Outlining**: Do not box every UI element inside heavy 1px solid borders.
- **Hierarchy via Contrast**: Use intentional whitespace, subtle background elevation (e.g. `#ffffff` on `#f8fafc`), and soft shadows instead of rigid borders.
- **Navigation Bar**: Clean floating or flush header without unnecessary, distracting `border-bottom` divider lines.
- **Active States**: Subtle outline or 1-2px accent ring on focus/selection only.

### 4. Color Palette & Contrast
- **Official Palette 1 (Signature Triad)**:
  - **`#2B2D42`** (Deep Space Slate / Dark Navy Charcoal): Primary Dark Canvas, Main Headings, and High-contrast dark surfaces.
  - **`#EF233C`** (Signature Crimson Red): Primary High-Visibility Accent, Active Triggers, and Primary Action CTAs.
  - **`#EDF2F4`** (Cool Crisp Off-White): Canvas, Light Backgrounds, and High-contrast Surfaces.
- **Accent Hierarchy**:
  - **1 Primary Accent**: High-visibility signature tint (`#EF233C` in Palette 1) for active highlights and primary action triggers.
  - **1 Secondary Accent**: Muted supporting tone (e.g., Slate `#8D99AE` or Cool Gray `#E2E8F0`) for inactive tabs, borders, and badges.
- **Garment Dynamic Contrast**: Automatic foreground contrast calculation—dark garments automatically switch print decals and preview text to crisp White (`#FFFFFF`) / `#EDF2F4`; light garments switch to Deep Charcoal / `#2B2D42`.

### 5. Buttons & Interactive States
- **Primary CTA**:
  - Background: Solid Primary Accent.
  - Text: High-contrast White, **NOHEMI bold, uppercase**.
  - Radius: **`4px`**.
  - Hover: Smooth brightness transition (`filter: brightness(1.08)`) with zero layout shift or pixel-jumping.
- **Secondary / Ghost Button**:
  - Background: Transparent or soft neutral fill (`#f1f5f9`).
  - Text: Dark neutral / Black.
  - Radius: **`4px`**.
- **Form Inputs**:
  - 4px radius, generous internal padding (`px-3.5 py-2.5`), clear focus ring (`focus:ring-2 focus:ring-emerald-500/20`), clean typography.

### 6. Layout & Engineering Philosophy
- **Whitespace**: Generous, deliberate padding and grid gaps. No cluttered layouts.
- **Pure Tech Stack (Strict)**: 
  - **No CSS Frameworks**: Strictly zero Tailwind CSS or utility-class frameworks.
  - **Clean Vanilla Web Standards**: Semantic HTML5, native modern CSS3 (CSS Variables, Flexbox, Grid), and Vanilla ES6+ JavaScript.

---

## 🛠️ Tech Stack

- **Frontend**: Vanilla JavaScript (ES6+), HTML5 Canvas 2D Texture Baker, Native CSS3, Lucide Icons.
- **3D Graphics**: WebGL (PlayCanvas Engine + Three.js PBR Fallback & Compositing).
- **Assets & Icons**: Custom Scalable Vector Graphics (SVG).
- **Backend Ready**: Django 5.x / Django REST Framework (DRF) with CORS enabled.
- **Testing**: Python 3 + Selenium WebDriver automated testing.

---

## 📄 License
MIT License. Free for portfolio, commercial, and personal usage.
