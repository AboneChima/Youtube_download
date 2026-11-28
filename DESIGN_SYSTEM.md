# Design System Documentation
**Created by Oracle**

## Philosophy

This design system is built on three core principles inspired by Apple's design language and the 12 principles of UI motion:

1. **Clarity** - Clean, legible, and purposeful design
2. **Deference** - Content takes center stage, UI recedes when appropriate
3. **Depth** - Visual layers and motion provide hierarchy and vitality

---

## 🎨 Color Palette

### Primary Colors
```css
--primary-color: #007AFF      /* iOS System Blue */
--secondary-color: #5AC8FA    /* Light Blue */
--success-color: #34C759      /* iOS System Green */
--error-color: #FF3B30        /* iOS System Red */
--warning-color: #FF9500      /* iOS System Orange */
```

### Neutral Colors
```css
--bg-color: #F2F2F7          /* iOS Background Gray */
--card-bg: #FFFFFF           /* Pure White */
--text-primary: #000000      /* Black */
--text-secondary: #8E8E93    /* iOS Gray */
--border-color: #E5E5EA      /* Light Border */
```

### Usage Guidelines
- **Primary Blue**: CTAs, links, active states
- **Success Green**: Completion, success states
- **Error Red**: Errors, destructive actions
- **Text Primary**: Headlines, body text
- **Text Secondary**: Supporting text, metadata

---

## 📐 Spacing System

Based on an 8-point grid system for consistency:

```css
--space-xs: 4px       /* Tight spacing */
--space-sm: 8px       /* Small gaps */
--space-md: 16px      /* Standard spacing */
--space-lg: 24px      /* Section spacing */
--space-xl: 32px      /* Large spacing */
--space-2xl: 48px     /* Extra large spacing */
```

### Application
- Use multiples of 4px for all spacing
- Maintain consistent vertical rhythm
- Increase spacing for emphasis

---

## 🔤 Typography

### Font Stack
```css
--font-system: -apple-system, BlinkMacSystemFont, 
               'SF Pro Display', 'SF Pro Text', 
               'Helvetica Neue', system-ui, sans-serif;
```

### Type Scale
```
Large Title:  36px / -1px letter-spacing / 700 weight
Title:        24px / -0.5px letter-spacing / 700 weight
Headline:     20px / -0.3px letter-spacing / 600 weight
Body:         17px / 0 letter-spacing / 400 weight
Subheadline:  15px / 0 letter-spacing / 400 weight
Footnote:     13px / 0.5px letter-spacing / 500 weight
Caption:      11px / 1px letter-spacing / 500 weight
```

### Guidelines
- Use negative letter-spacing for large text
- Increase letter-spacing for small, uppercase text
- Line-height: 1.4-1.6 for body text

---

## 🎭 Shadows & Elevation

Progressive elevation system for depth:

```css
--shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.04)
--shadow: 0 4px 16px rgba(0, 0, 0, 0.08)
--shadow-lg: 0 12px 32px rgba(0, 0, 0, 0.12)
--shadow-xl: 0 20px 48px rgba(0, 0, 0, 0.16)
```

### Elevation Levels
1. **Level 0** (Flat): Background elements
2. **Level 1** (shadow-sm): Input fields
3. **Level 2** (shadow): Cards, buttons
4. **Level 3** (shadow-lg): Modals, popovers
5. **Level 4** (shadow-xl): Toasts, notifications

---

## ⚡ Motion & Animation

### Timing Functions
```css
--ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1)
--ease-in-out-circ: cubic-bezier(0.85, 0, 0.15, 1)
--spring: cubic-bezier(0.68, -0.55, 0.265, 1.55)
```

### Duration Scale
```css
--duration-instant: 100ms    /* Instant feedback */
--duration-fast: 200ms       /* Quick transitions */
--duration-normal: 350ms     /* Standard animations */
--duration-slow: 500ms       /* Deliberate motion */
```

### 12 Principles of UI Motion (Applied)

#### 1. **Easing**
Natural motion curves using cubic-bezier:
- Expo easing for most transitions
- Spring for bouncy interactions
- Circ for smooth curves

#### 2. **Offset & Delay**
Staggered animations for related elements:
```css
animation-delay: calc(var(--index) * 50ms);
```

#### 3. **Parenting**
Connected motion - child elements follow parent:
- Hover states affect nested elements
- Group animations maintain relationships

#### 4. **Transformation**
Scale, rotate, translate for depth:
```css
transform: translateY(-2px) scale(1.02);
```

#### 5. **Value Change**
Smooth property transitions:
```css
transition: all var(--duration-normal) var(--ease-out-expo);
```

#### 6. **Masking**
Reveal animations using clip-path:
```css
clip-path: inset(0 100% 0 0); /* Hidden */
clip-path: inset(0 0 0 0);    /* Revealed */
```

#### 7. **Overlay**
Backdrop blur for modal layers:
```css
backdrop-filter: saturate(180%) blur(20px);
```

#### 8. **Cloning**
Ripple effects simulate element duplication:
```css
.btn::before { /* Cloned element */ }
```

#### 9. **Obscuration**
Blur effects for depth of field:
```css
filter: blur(10px);
```

#### 10. **Parallax**
Different speed layers for depth:
```css
transform: translateY(calc(var(--scroll) * 0.5));
```

#### 11. **Dimensionality**
3D transformations:
```css
transform: perspective(600px) rotateY(10deg);
```

#### 12. **Dolly & Zoom**
Scale with position changes:
```css
transform: scale(1.05) translateY(-10px);
```

---

## 🔘 Components

### Buttons

**Primary Button**
- Background: Primary blue
- Hover: Lift + shadow increase
- Active: Scale down (0.98)
- Ripple effect on press

**Secondary Button**
- Background: Transparent blue tint
- Hover: Darker tint
- Active: Scale down

**Specifications:**
```css
Padding: 16px
Border-radius: 14px
Font-size: 17px
Font-weight: 600
Min-height: 48px (touch)
```

### Cards

**Standard Card**
- Border-radius: 20px
- Shadow: --shadow
- Hover: Lift + shadow-lg
- Background: --card-bg

**Video Card**
- Aspect ratio: 16:9
- Thumbnail overlay effects
- Platform badge with blur

### Input Fields

**Text Input**
- Border: 2px solid
- Focus: Blue border + shadow ring
- Placeholder: 60% opacity
- Transition: 350ms expo

---

## 🎨 Glassmorphism

Applied to header and overlays:

```css
background: rgba(255, 255, 255, 0.72);
backdrop-filter: saturate(180%) blur(20px);
-webkit-backdrop-filter: saturate(180%) blur(20px);
```

### Requirements
- Semi-transparent background
- Backdrop blur (20px minimum)
- Saturation boost (180%)
- Subtle border

---

## 📱 Responsive Breakpoints

### Mobile First
```css
/* Mobile: < 640px (default) */
/* Tablet: 641px - 1023px */
/* Desktop: ≥ 1024px */
```

### Touch Targets
- Minimum: 44x44px (iOS guidelines)
- Recommended: 48x48px
- Spacing: 8px between targets

---

## ♿ Accessibility

### Color Contrast
- Text on white: AA compliant
- Primary blue: 4.5:1 ratio minimum
- Secondary text: 3:1 ratio

### Motion
- Respect prefers-reduced-motion
- Provide static alternatives
- Keep animations under 500ms

### Focus States
- Visible focus rings
- 4px blue glow
- Never hide :focus

### Screen Readers
- Semantic HTML
- ARIA labels where needed
- Skip links for navigation

---

## 🌙 Dark Mode (Future)

Prepared but not yet implemented:

```css
@media (prefers-color-scheme: dark) {
    --bg-color: #000000;
    --card-bg: #1C1C1E;
    --text-primary: #FFFFFF;
    --text-secondary: #98989D;
    --border-color: #38383A;
}
```

---

## 🎯 Platform-Specific Details

### iOS Optimizations
- Safe area insets for notch
- Webkit tap highlight removal
- Touch callout disabled
- Momentum scrolling

### Android
- Material-like ripples
- System font fallback
- Chrome install prompt

### Desktop
- Hover states enabled
- Cursor: pointer on interactive
- Scroll behavior: smooth
- Custom scrollbars

---

## 📊 Animation Examples

### Entry Animations
```css
fadeInUp: opacity 0→1, translateY 30px→0
slideUp: opacity 0→1, scale 0.96→1
scaleIn: scale 0.5→1, opacity 0→1
```

### Interaction Animations
```css
buttonPress: scale 1→0.98
ripple: scale 0→2.5, opacity 1→0
shimmer: background position animation
```

### Success Animations
```css
successPop: scale 0→1.2→0.9→1 (spring)
elasticBounce: multi-stage bounce
```

---

## 🎓 Design Decisions

### Why iOS-inspired?
- Familiar to billions of users
- Clean, proven design language
- Excellent motion principles
- Strong accessibility foundation

### Why These Animations?
- Based on WWDC presentations
- Physics-based motion feels natural
- Guides user attention
- Provides feedback

### Why This Color Palette?
- High contrast for readability
- Accessible color ratios
- Familiar system colors
- Professional appearance

---

## 🔧 Developer Guidelines

### Adding New Components
1. Follow spacing system
2. Use CSS variables
3. Include hover/active states
4. Add focus styles
5. Test on mobile
6. Respect reduced motion

### Animation Checklist
- [ ] Duration < 500ms
- [ ] Uses easing functions
- [ ] Has reduced-motion fallback
- [ ] Doesn't block interaction
- [ ] Provides visual feedback

### Accessibility Checklist
- [ ] 4.5:1 color contrast
- [ ] 44x44px touch targets
- [ ] Keyboard navigable
- [ ] Screen reader friendly
- [ ] Visible focus states
- [ ] Clear error messages

---

## 📚 Resources

### Inspiration
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [WWDC Design Sessions](https://developer.apple.com/videos/design/)
- [12 Principles of UX in Motion](https://medium.com/ux-in-motion)

### Tools Used
- SF Pro Font Family
- CSS Custom Properties
- Native CSS Animations
- SVG Icons
- Semantic HTML5

---

**Designed by Oracle**
*Following Apple's design excellence & modern UI motion principles*
