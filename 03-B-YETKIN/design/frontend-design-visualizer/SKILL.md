---
name: frontend-design-visualizer
description: >-
  İleri UI/UX bileşen tasarımı: üretken UI, dinamik yerleşim matematiği, tema motoru ve
  etkileşimli grafikler. Frontend bileşen, HTML artefaktı veya karmaşık duyarlı yerleşim
  tasarlarken kullan.
---

# Frontend Design & Visualizer Skill

## Overview
Guides the creation of modern, responsive, and visually striking frontend UI components, interactive web artifacts, and dynamic layout architectures.

---

## Core Guidelines

### 1. Theme Engine & Color Tokens
- Use CSS custom properties / design tokens for light and dark modes:
  ```css
  :root {
    --bg-primary: #ffffff;
    --text-primary: #111827;
    --border-color: #e5e7eb;
    --accent-color: #f59e0b;
  }
  html.dark {
    --bg-primary: #0f172a;
    --text-primary: #f8fafc;
    --border-color: #334155;
    --accent-color: #fbbf24;
  }
  ```
- Always ensure `"use client"` directive is placed at the top of client-side React interactive components.

### 2. Dynamic Layout Math & Responsiveness
- Avoid hardcoding static pixel offsets (`top: 12px`, `height: 450px`).
- Use fluid layout math (`min(100%, 1200px)`, `clamp(1rem, 5vw, 3rem)`, `flex-wrap: wrap`, CSS Grid `repeat(auto-fit, minmax(280px, 1fr))`).

### 3. Generative UI & Visual Artifacts
- When outputting HTML/SVG/D3 visual artifacts:
  - Render self-contained, interactive components.
  - Ensure zero external broken image links.
  - Provide smooth micro-interactions (`transition: all 0.2s ease-in-out`).

### 4. Accessibility & Contract Preservation
- Include accessible ARIA labels (`aria-label`, `role="button"`).
- Preserve existing component props and API contracts when updating components.
