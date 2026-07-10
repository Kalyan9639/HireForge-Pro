**HireForge-Pro is an AI-powered ATS Alternative** that matches resumes against job descriptions. 

# Refactored Frontend Architecture:

## **Core Pages (5-7 pages only):**

1. **Landing Page** — Value prop (AI resume-JD matching), pricing tiers, testimonials
2. **Dashboard** — Main hub, recent analyses, quick access
3. **Resume Upload & Analysis** — Upload resume → Upload JD → Get AI score/match
4. **Results/Reports** — Match percentage, gap analysis, recommendations
5. **Resume Library** — Store, manage, organize saved resumes
6. **JD Library** — Store, manage JD templates
7. **Account & Subscription** — Profile, billing, usage stats

---

## **Navigation Approach:**

**Top Bar + Minimal Sidebar:**
- **Top Bar**: Logo, Search (find resume/JD), Notifications, Upgrade button, User dropdown
- **Collapsible Sidebar** (left side, 200px, icon-based):
  - Dashboard, Upload New, My Resumes, My JDs, Reports, Settings
  - Minimal—users spend 80% time on the **Upload & Results** page

---

## **Key UI Layout:**

### **Landing Page:**
- Gradient background (Tech-forward blues: `#1E3A8A` → `#7C3AED`)
- Hero: "AI-Powered Resume Matcher" with animated comparison visualization
- Feature cards: Speed, Accuracy, Detailed Insights
- Pricing section with annual/monthly toggle
- CTA: "Try Free" or "Start Matching"

### **Upload & Analysis Page** (Core):
- **Two-Column Layout:**
  - **Left**: Resume upload (drag-drop or file picker)
  - **Right**: JD upload (paste text or upload)
- **Below**: Submit button → Shows loading animation
- Clean, focused—no distractions

### **Results Page:**
- **Match Score** (large, animated circle/gauge: 0-100%)
- **Breakdown**:
  - Skills match (with visual indicators)
  - Experience alignment
  - Education fit
- **Gaps Identified** (what's missing)
- **Recommendations** (how to improve resume)
- **Action Buttons**: Download Report, Try Another, Save to Library

### **Resume/JD Library:**
- Card grid with search/filter
- Quick preview modal
- Bulk actions (delete, organize into folders)
- Reuse saved items in new analyses

---

## **Design System:**

**Colors:**
- Primary: Deep Blue (`#1E3A8A`)
- Secondary: Purple (`#7C3AED`)
- Success: Green (`#10B981`)
- Warning: Amber (`#F59E0B`)
- Neutral: Gray palette

**Animations:**
- Match score → Animated number counter
- Skill badges → Stagger animation
- Results loading → Smooth skeleton screens
- Transitions → Fade-in/slide-in effects

---

## **Tech Stack (Next.js):**
```
Frontend:
- Next.js 14+ (App Router)
- React 18+
- TailwindCSS + Shadcn/ui
- Framer Motion (animations)
- Zustand (state management)
- React Hook Form + Zod (forms)

APIs to Backend:
- Axios/Fetch for Python backend calls
- WebSocket (optional, for real-time analysis feedback)
```

---

## **Project Structure:**
```
src/
├── app/
│   ├── (auth)/
│   │   ├── login/
│   │   └── signup/
│   ├── (dashboard)/
│   │   ├── layout.tsx (sidebar + topbar)
│   │   ├── page.tsx (dashboard)
│   │   ├── upload/page.tsx (resume-jd upload)
│   │   ├── results/page.tsx (match results)
│   │   ├── resumes/page.tsx (library)
│   │   ├── jds/page.tsx (library)
│   │   └── settings/page.tsx
│   ├── landing/page.tsx
│   └── layout.tsx (root)
├── components/
│   ├── ui/ (buttons, cards, modals)
│   ├── MatchScore.tsx
│   ├── UploadZone.tsx
│   └── ResultsBreakdown.tsx
├── hooks/ (custom hooks)
├── services/ (API calls to Python backend)
└── types/ (TypeScript interfaces)
```

---

## **Key Differentiators for Your ATS:**
- **Speed indicator**: Show analysis time
- **Confidence score**: Display AI confidence level
- **Export options**: PDF report of results
- **Batch analysis**: Upload multiple resumes against one JD
- **Comparison view**: Side-by-side resume vs. JD

This keeps the UX focused, distraction-free, and optimized for the core task: **quick, accurate resume-JD matching**.
