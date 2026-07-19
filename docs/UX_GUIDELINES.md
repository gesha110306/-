# HostPilot AI - UX & UI Guidelines

This document maps out the design principles and guidelines for **HostPilot AI**. It guarantees that any future developer or team extending the application will preserve the high-end, premium productivity tool feeling.

---

## 1. Aesthetic Direction: Premium Developer Tooling

Our design is inspired by modern productivity products such as **Linear**, **Notion**, **Raycast**, and **Vercel**:
- **Minimalist**: High information density without clutter.
- **Modern**: Spacious borders, dark-first accents, custom grid cards, and precise, crisp icons.
- **AI-First**: An active, intelligent assistant atmosphere. We emphasize tool readiness, scanning states, and clear diagnostics.

---

## 2. Color Palette & Dark-Theme First

Since HostPilot AI is a private, long-term personal application, **Dark Mode is the primary design target**. A light mode support layer is fully prepared, but all primary styling should lead with the Dark Theme:

- **Background**: Near-black/Zinc (`#09090B`). This reduces eye strain during active property listing scanning.
- **Surface**: Zinc 900 (`#18181B`). Applied on container surfaces, card backgrounds, and text fields.
- **Primary Accent**: Violet 500 (`#8B5CF6`). Symbolizes intelligence, AI workflows, and assistant functions. Used for buttons, progress bars, and active state indicators.
- **Secondary Accent**: Emerald 500 (`#10B981`). Used for growth metrics, sales funnels, and positive active leads counters.
- **Tertiary Accent**: Blue 500 (`#3B82F6`). Used for media, video generation stats, and analytics metrics.
- **Borders**: Subtle Zinc 800 (`#27272A`). Used for flat, sharp dividers and form border configurations.

---

## 3. Typography Hierarchy

We use a crisp, geometric typographic structure:
- **Display Texts**: Bold/Extra-Bold weights with close letter spacing (`letterSpacing: -1.0` or `-0.5`). Gives a clean, commanding header feel.
- **Section Labels**: All-caps, small font-size, bold weights with wide spacing (`letterSpacing: 1.5`). Used to structure dashboards elegantly (e.g. `OVERVIEW`, `QUICK ACTIONS`).
- **Body Texts**: Comfortable heights (`1.4` to `1.5` line spacing) using neutral gray tones (`Zinc 400`) to maximize legibility.

---

## 4. Key Reusable UI Component Guidelines

### 4.1 Statistics Cards (`_StatCard`)
- Flat card appearance with thin border strokes instead of heavy shadows.
- Features a header title, a localized specific accent color icon, and a large display metric (Extra-bold).
- Layout adapts dynamically from a 3-column row on tablet/desktop to a scrollable list on compact mobile screens.

### 4.2 Quick Action Tiles (`_QuickActionTile`)
- Highlight-on-hover / Ink-well touch response.
- Encapsulated icon within a light primary-tinted square background.
- Right-aligned subtle chevron indicating navigate action.

### 4.3 Empty State Containers
- Centered layout displaying a subtle, dimmed hollow icon.
- Short descriptive caption with helper instructions, suggesting quick action options to populate the data.
- Never use blank screens; always guide the owner gracefully.

---

## 5. Animation Guidelines

- **Avoid Excessive Animations**: Do not include spinning loaders, complex page transitions, or bouncy lists.
- **Sleek & Fast**: Personal productivity utilities should feel instantaneous. Prefer static premium layouts or simple linear progress bars (`LinearProgressIndicator`) that convey high performance.
