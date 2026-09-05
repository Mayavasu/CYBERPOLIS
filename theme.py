THEME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600&family=Syne:wght@600;700&display=swap');

:root {
  --bg-deep: #0a1018;
  --bg-slate: #121a26;
  --line-teal: #2ec5ff;
  --line-teal-dim: rgba(46, 197, 255, 0.35);
  --signal-amber: #f0a14a;
  --signal-amber-hot: #ffb85c;
  --text-primary: #e8eef6;
  --text-muted: #8a9bb0;
  --text-dim: #5c6d82;
  --glow-teal: rgba(46, 197, 255, 0.28);
  --glow-amber: rgba(240, 161, 74, 0.22);
  --font-display: 'Syne', sans-serif;
  --font-body: 'Sora', sans-serif;
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
}

body, .q-page, .nicegui-content {
  font-family: var(--font-body) !important;
  background: var(--bg-deep) !important;
  color: var(--text-primary) !important;
}

.nicegui-content {
  padding: 0 !important;
}

.q-page {
  min-height: 100vh !important;
  padding: 0 !important;
}

.cp-shell {
  min-height: 100vh;
  width: 100%;
}

/* Entry */
.cp-hero {
  position: relative;
  min-height: 100vh;
  display: block;
  overflow: visible;
  padding: 0;
  background: #050a12;
}

.cp-hero-photo {
  position: fixed;
  inset: 0;
  background:
    url("/static/hero-metropolis.png") center center / cover no-repeat;
  transform: scale(1.02);
  filter: brightness(0.95) contrast(1.08) saturate(1.08);
  pointer-events: none;
  z-index: 0;
}

.cp-hero-veil {
  position: fixed;
  inset: 0;
  background:
    radial-gradient(ellipse 55% 50% at 50% 48%, rgba(5, 10, 18, 0.28), rgba(5, 10, 18, 0.58) 72%),
    linear-gradient(180deg, rgba(5, 10, 18, 0.35) 0%, rgba(5, 10, 18, 0.2) 38%, rgba(5, 10, 18, 0.65) 100%);
  pointer-events: none;
  z-index: 1;
}

.cp-hero-content {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  text-align: center;
  max-width: min(96vw, 56rem);
  width: 100%;
  margin: 0 auto;
  padding: clamp(3.5rem, 12vh, 6rem) 2rem clamp(2rem, 5vh, 3rem);
  overflow: visible;
}

.cp-eyebrow {
  margin: 0 0 1rem;
  font-size: 0.75rem;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  color: #ffffff;
  animation: cp-fade-up 0.9s var(--ease-out) both;
}

.cp-wordmark-text {
  width: auto;
  height: auto;
  font-family: var(--font-display);
  font-size: clamp(2.4rem, 9vw, 4.75rem);
  font-weight: 700;
  letter-spacing: 0.14em;
  color: #fff;
  line-height: 1.05;
  filter: drop-shadow(0 0 28px rgba(46, 197, 255, 0.28));
}

.cp-wordmark-motto {
  margin: 0.65rem 0 0;
  font-size: clamp(0.85rem, 2.2vw, 1rem);
  letter-spacing: 0.12em;
  color: rgba(255, 255, 255, 0.82);
  animation: cp-fade-up 0.9s var(--ease-out) 0.18s both;
}

.cp-wordmark {
  width: min(92vw, 52rem);
  height: auto;
  display: block;
  margin: 0 auto;
  object-fit: contain;
  background: transparent !important;
  box-shadow: none !important;
  animation: cp-fade-up 0.9s var(--ease-out) 0.12s both;
  filter: drop-shadow(0 0 28px rgba(46, 197, 255, 0.28));
}

.cp-wordmark,
.cp-wordmark.q-img,
.cp-wordmark .q-img,
.cp-wordmark .q-img__container,
.cp-wordmark .q-img__content,
.cp-wordmark .q-img__image {
  background: transparent !important;
  background-color: transparent !important;
}

.cp-wordmark img,
.cp-wordmark .q-img__image {
  object-fit: contain !important;
  background: transparent !important;
  mix-blend-mode: screen;
}

.cp-btn-amber {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-top: 0;
  padding: 0.95rem 1.85rem;
  background: #e7f2f7 !important;
  color: #0a1520 !important;
  font-weight: 600;
  font-size: 0.95rem;
  letter-spacing: 0.04em;
  border-radius: 4px;
  border: 1px solid rgba(255, 255, 255, 0.35) !important;
  text-decoration: none;
  box-shadow: 0 0 24px rgba(46, 197, 255, 0.18);
  transition: background 0.2s var(--ease-out), transform 0.2s var(--ease-out), box-shadow 0.2s;
  cursor: pointer;
}

.cp-btn-amber:hover {
  background: #f5fafc !important;
  box-shadow: 0 0 28px rgba(46, 197, 255, 0.28);
  transform: translateY(-2px);
}

.cp-btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.95rem 1.85rem;
  background: rgba(10, 20, 32, 0.35) !important;
  color: #f2f7fa !important;
  font-weight: 600;
  font-size: 0.95rem;
  letter-spacing: 0.04em;
  border-radius: 4px;
  border: 1px solid rgba(231, 242, 247, 0.45) !important;
  text-decoration: none;
  backdrop-filter: blur(6px);
  transition: border-color 0.2s, background 0.2s, transform 0.2s, color 0.2s;
  cursor: pointer;
}

.cp-btn-ghost:hover {
  border-color: rgba(231, 242, 247, 0.8) !important;
  background: rgba(231, 242, 247, 0.12) !important;
  color: #ffffff !important;
  transform: translateY(-2px);
}

.cp-cta-row {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.85rem;
  width: min(100%, 22rem);
  margin-top: 2.75rem;
  animation: cp-fade-up 0.9s var(--ease-out) 0.32s both;
}

.cp-cta-row > :first-child,
.cp-cta-row > :last-child {
  justify-self: unset;
  width: 100%;
}

.cp-cta-row .cp-btn-amber,
.cp-cta-row .cp-btn-ghost {
  width: 100%;
  box-sizing: border-box;
}

.cp-cta-or {
  margin: 0;
  text-align: center;
  color: rgba(255, 255, 255, 0.75);
  font-size: 0.85rem;
  letter-spacing: 0.08em;
  text-transform: lowercase;
}

.cp-about {
  position: relative;
  z-index: 2;
  max-width: min(92vw, 72rem);
  margin: 0 auto;
  padding: clamp(3rem, 10vh, 5.5rem) 1.75rem 4rem;
  color: var(--text-primary);
}

.cp-about-kicker {
  margin: 0;
  font-size: 0.7rem;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--line-teal);
}

.cp-about-lead {
  margin: 0.75rem 0 2.25rem;
  font-size: 1.15rem;
  line-height: 1.55;
  color: rgba(255, 255, 255, 0.9);
  max-width: 46rem;
}

.cp-about-districts {
  margin-bottom: 2.5rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid var(--line-teal-dim);
}

.cp-about-districts-sub {
  margin: 0 0 1.25rem;
  color: var(--text-muted);
  font-size: 0.9rem;
  line-height: 1.45;
}

.cp-district-carousel {
  overflow: hidden;
  width: 100%;
  padding: 0.25rem 0;
  mask-image: linear-gradient(90deg, transparent, black 6%, black 94%, transparent);
  -webkit-mask-image: linear-gradient(90deg, transparent, black 6%, black 94%, transparent);
}

.cp-district-track {
  display: flex;
  gap: 1rem;
  width: max-content;
  animation: cp-district-scroll 55s linear infinite;
  animation-play-state: running !important;
  will-change: transform;
}

.cp-district-track:hover,
.cp-district-carousel:hover .cp-district-track {
  animation-play-state: running !important;
}

.cp-district-card {
  flex: 0 0 min(280px, 78vw);
  padding: 1rem 1.1rem;
  border: 1px solid var(--line-teal-dim);
  border-radius: 4px;
  background: rgba(10, 16, 24, 0.82);
  backdrop-filter: blur(8px);
  pointer-events: none;
  user-select: none;
  text-align: center;
}

.cp-district-carousel .cp-district-name {
  margin: 0 0 0.45rem;
  font-family: var(--font-display);
  font-size: 0.82rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: #fff;
}

.cp-district-carousel .cp-district-blurb {
  margin: 0;
  font-size: 0.76rem;
  line-height: 1.4;
  color: rgba(232, 238, 246, 0.78);
}

@keyframes cp-district-scroll {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}

.cp-about-blocks {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.75rem 2rem;
}

.cp-about-block {
  padding-top: 1.35rem;
  border-top: 1px solid var(--line-teal-dim);
}

@media (max-width: 900px) {
  .cp-about-blocks {
    grid-template-columns: 1fr;
  }
}

.cp-about-heading {
  margin: 0 0 0.75rem;
  font-family: var(--font-display);
  font-size: 1.2rem;
  font-weight: 700;
  letter-spacing: 0.02em;
}

.cp-about-body,
.cp-about-body .nicegui-markdown,
.cp-about-body p,
.cp-about-body li {
  color: rgba(232, 238, 246, 0.82) !important;
  font-size: 0.95rem;
  line-height: 1.55;
}

.cp-about-body ul {
  margin: 0;
  padding-left: 1.15rem;
}

.cp-about-body li {
  margin: 0.35rem 0;
}

.cp-about-body strong {
  color: #fff !important;
  font-weight: 600;
}

.cp-about-body em {
  color: var(--line-teal) !important;
  font-style: italic;
}

.cp-auth {
  position: relative;
  min-height: 100vh;
  min-height: 100dvh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem 1.25rem;
  overflow: hidden;
  background: #050a12;
}

.cp-auth-photo {
  position: absolute;
  inset: 0;
  background: url("/static/hero-metropolis.png") center center / cover no-repeat;
  filter: brightness(1.05) saturate(1.05);
  pointer-events: none;
}

.cp-auth-veil {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 50% 45% at 50% 45%, rgba(5, 10, 18, 0.45), rgba(5, 10, 18, 0.82));
  pointer-events: none;
}

.cp-auth-panel {
  position: relative;
  z-index: 1;
  width: min(100%, 26rem);
  padding: 1.75rem 1.5rem 1.5rem;
  border: 1px solid var(--line-teal-dim);
  background: rgba(10, 16, 24, 0.88);
  backdrop-filter: blur(10px);
  animation: cp-fade-up 0.7s var(--ease-out) both;
}

.cp-auth-title {
  margin: 0.35rem 0 0;
  font-family: var(--font-display);
  font-size: 1.75rem;
  font-weight: 700;
}

.cp-auth-sub {
  margin: 0.45rem 0 1.35rem;
  color: var(--text-muted);
  font-size: 0.9rem;
}

.cp-auth-field {
  width: 100%;
  margin-bottom: 0.85rem;
}

.cp-auth-field .q-field__control,
.cp-auth-field .q-field__native,
.cp-auth-field input {
  color: var(--text-primary) !important;
}

.cp-auth-error {
  margin: 0 0 0.85rem;
  color: #ff8f8f;
  font-size: 0.85rem;
  min-height: 1.2em;
}

.cp-auth-actions {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-top: 0.5rem;
}

.cp-auth-switch {
  margin-top: 1rem;
  text-align: center;
  font-size: 0.85rem;
  color: var(--text-muted);
}

.cp-auth-switch a {
  color: var(--line-teal);
  text-decoration: none;
  font-weight: 600;
}

.cp-auth-back {
  display: inline-block;
  margin-bottom: 0.75rem;
  font-size: 0.8rem;
  color: var(--text-muted);
  text-decoration: none;
}

.cp-auth-back:hover {
  color: var(--line-teal);
}

.cp-auth-hint {
  margin: 0 0 0.85rem;
  font-size: 0.75rem;
  color: var(--text-dim);
  line-height: 1.45;
}

.cp-pw-checklist {
  list-style: none;
  margin: 0 0 0.85rem;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.cp-pw-ok,
.cp-pw-missing {
  margin: 0;
  font-size: 0.75rem;
}

.cp-pw-ok {
  color: #7dd3a0;
}

.cp-pw-missing {
  color: var(--text-dim);
}

.cp-admin {
  min-height: 100vh;
  background:
    radial-gradient(ellipse 80% 40% at 50% 0%, rgba(46, 197, 255, 0.08), transparent 55%),
    var(--bg-deep);
  padding: 1.5rem 1.25rem 2.5rem;
}

.cp-admin-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 1rem;
  align-items: flex-start;
  max-width: 720px;
  margin: 0 auto 1.5rem;
}

.cp-admin-title {
  margin: 0.25rem 0 0;
  font-family: var(--font-display);
  font-size: 1.85rem;
  font-weight: 700;
}

.cp-admin-actions {
  display: flex;
  align-items: center;
  gap: 0.85rem;
}

.cp-admin-meta {
  margin: 0;
  color: var(--signal-amber);
  font-size: 0.85rem;
  letter-spacing: 0.04em;
}

.cp-admin-board {
  max-width: 720px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 0.85rem;
}

.cp-admin-empty {
  color: var(--text-muted);
  padding: 1.5rem 0;
}

.cp-admin-card {
  border: 1px solid var(--line-teal-dim);
  background: rgba(18, 26, 38, 0.9);
  padding: 1.1rem 1.15rem;
}

.cp-admin-name {
  margin: 0;
  font-family: var(--font-display);
  font-weight: 600;
  font-size: 1.15rem;
}

.cp-admin-email {
  margin: 0.25rem 0 0;
  color: var(--line-teal);
  font-size: 0.9rem;
}

.cp-admin-time {
  margin: 0.35rem 0 0;
  color: var(--text-dim);
  font-size: 0.75rem;
}

.cp-admin-card-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem;
  margin-top: 1rem;
}

/* City overview */
.cp-city {
  min-height: 100vh;
  background:
    radial-gradient(ellipse 90% 50% at 50% 0%, rgba(46, 197, 255, 0.1), transparent 55%),
    var(--bg-deep);
}

.cp-header {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem 2rem;
  padding: 1.25rem 1.5rem 0.75rem;
  border-bottom: 1px solid var(--line-teal-dim);
}

.cp-brand-link {
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 1.15rem;
  letter-spacing: 0.08em;
  color: var(--text-primary);
  text-decoration: none;
}

.cp-brand-link:hover { color: var(--line-teal); }

.cp-header-motto {
  margin: 0.2rem 0 0;
  font-size: 0.75rem;
  color: var(--text-dim);
}

.cp-stats {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem 1.25rem;
  justify-content: flex-end;
}

.cp-stat-label {
  font-size: 0.7rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--text-dim);
  margin-right: 0.35rem;
}

.cp-stat-value {
  font-family: var(--font-display);
  font-weight: 600;
  color: var(--line-teal);
}

.cp-visited {
  margin: 0.35rem 0 0;
  font-size: 0.7rem;
  color: var(--text-muted);
  text-align: right;
}

.cp-citizen-toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 0.65rem 0.85rem;
  margin-bottom: 0.65rem;
}

.cp-citizen-identity {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.cp-citizen-name {
  font-size: 0.82rem;
  color: rgba(255, 255, 255, 0.88);
}

.cp-president-badge {
  padding: 0.2rem 0.5rem;
  border-radius: 3px;
  border: 1px solid rgba(240, 161, 74, 0.45);
  background: rgba(240, 161, 74, 0.12);
  color: #f0c27a;
  font-size: 0.62rem;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.cp-president-link {
  font-size: 0.78rem;
  color: var(--line-teal);
  text-decoration: none;
  letter-spacing: 0.04em;
}

.cp-president-link:hover {
  color: #fff;
}

.cp-logout-btn {
  padding: 0.45rem 0.85rem !important;
  font-size: 0.75rem !important;
  min-height: unset !important;
}

.cp-district-header-tools {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.35rem;
}

.cp-district-header-tools .cp-citizen-toolbar {
  margin-bottom: 0;
}

.cp-map-section {
  max-width: 1100px;
  margin: 0 auto;
  padding: 1.5rem 1.25rem 2rem;
}

.cp-title {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(1.75rem, 4vw, 2.4rem);
  font-weight: 700;
}

.cp-subtitle {
  margin: 0.4rem 0 1.5rem;
  color: var(--text-muted);
  font-size: 0.95rem;
}

.cp-map {
  position: relative;
  min-height: min(62vh, 520px);
  border: 1px solid var(--line-teal-dim);
  border-radius: 2px;
  background:
    radial-gradient(circle at 30% 40%, var(--glow-teal), transparent 35%),
    radial-gradient(circle at 70% 60%, var(--glow-amber), transparent 40%),
    linear-gradient(160deg, var(--bg-slate) 0%, #0e1620 55%, #152030 100%);
  overflow: hidden;
  animation: cp-map-reveal 1s var(--ease-out) both;
}

.cp-arteries {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.cp-arteries path {
  fill: none;
  stroke: var(--line-teal-dim);
  stroke-width: 0.35;
  stroke-dasharray: 2 1.5;
  opacity: 0.7;
}

.cp-hotspot {
  position: absolute;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.35rem;
  z-index: 1;
  text-decoration: none;
  color: inherit;
  transition: transform 0.25s var(--ease-out);
}

.cp-hotspot:hover {
  transform: translate(-50%, -50%) scale(1.08);
  z-index: 2;
}

.cp-dot {
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: var(--line-teal);
  border: 2px solid var(--bg-deep);
  animation: cp-hotspot-glow 2.8s ease-in-out infinite;
}

.cp-hotspot.touched .cp-dot {
  background: var(--signal-amber);
  animation: none;
  box-shadow: 0 0 12px var(--glow-amber);
}

.cp-hotspot-label {
  font-size: 0.65rem;
  font-weight: 500;
  letter-spacing: 0.04em;
  text-align: center;
  color: var(--text-primary);
  background: rgba(10, 16, 24, 0.82);
  padding: 0.2rem 0.45rem;
  border-radius: 4px;
  border: 1px solid var(--line-teal-dim);
  max-width: 7.5rem;
  line-height: 1.25;
}

.cp-hotspot:hover .cp-hotspot-label {
  border-color: var(--line-teal);
}

.cp-hotspot.touched .cp-hotspot-label {
  border-color: rgba(240, 161, 74, 0.45);
}

/* District */
.cp-district {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  background:
    radial-gradient(ellipse 70% 50% at 80% 10%, var(--glow-amber), transparent 50%),
    radial-gradient(ellipse 60% 45% at 10% 80%, var(--glow-teal), transparent 50%),
    linear-gradient(180deg, var(--bg-slate), var(--bg-deep));
}

.cp-district-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.25rem 1.5rem;
}

.cp-back {
  font-size: 0.85rem;
  color: var(--text-muted);
  text-decoration: none;
}

.cp-back:hover { color: var(--line-teal); }

.cp-scene {
  max-width: 38rem;
  margin: 0 auto;
  padding: 1rem 1.5rem 3rem;
  animation: cp-fade-up 0.9s var(--ease-out) both;
}

.cp-kicker {
  margin: 0;
  font-size: 0.7rem;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--text-dim);
}

.cp-district .cp-district-name {
  margin: 0.5rem 0 0;
  font-family: var(--font-display);
  font-size: clamp(2rem, 6vw, 3rem);
  font-weight: 700;
  line-height: 1.1;
}

.cp-blurb {
  margin: 1rem 0 0;
  font-size: 1.05rem;
  line-height: 1.5;
}

.cp-tone {
  margin: 0.5rem 0 0;
  font-size: 0.9rem;
  color: var(--text-muted);
  font-style: italic;
}

.cp-activity {
  margin-top: 2.5rem;
  padding-top: 1.75rem;
  border-top: 1px solid var(--line-teal-dim);
}

.cp-prompt {
  margin: 0 0 1.25rem;
  font-family: var(--font-display);
  font-size: 1.2rem;
  font-weight: 600;
  line-height: 1.35;
}

.cp-choices {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.cp-choice {
  width: 100%;
  text-align: left !important;
  padding: 1rem 1.15rem !important;
  background: transparent !important;
  border: 1px solid var(--line-teal-dim) !important;
  border-radius: 4px !important;
  color: var(--text-primary) !important;
  font-size: 0.95rem !important;
  line-height: 1.4;
  cursor: pointer;
  transition: border-color 0.2s, background 0.2s, transform 0.2s;
}

.cp-choice:hover {
  border-color: var(--signal-amber) !important;
  background: rgba(240, 161, 74, 0.08) !important;
  transform: translateX(4px);
}

.cp-outcome {
  padding-top: 0.25rem;
  animation: cp-fade-up 0.55s var(--ease-out) both;
}

.cp-outcome-label {
  margin: 0;
  font-size: 0.7rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--signal-amber);
}

.cp-outcome-choice {
  margin: 0.65rem 0 0;
  font-family: var(--font-display);
  font-weight: 600;
  font-size: 1.1rem;
}

.cp-outcome-text {
  margin: 0.75rem 0 0;
  color: var(--text-muted);
  line-height: 1.55;
}

.cp-missing {
  min-height: 100vh;
  display: grid;
  place-content: center;
  gap: 0.75rem;
  text-align: center;
  padding: 2rem;
}

@keyframes cp-fade-up {
  from { opacity: 0; transform: translateY(18px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes cp-map-reveal {
  from { opacity: 0; transform: scale(0.97); }
  to { opacity: 1; transform: scale(1); }
}

@keyframes cp-hotspot-glow {
  0%, 100% { box-shadow: 0 0 0 0 var(--glow-teal); }
  50% { box-shadow: 0 0 0 8px transparent; }
}

@keyframes cp-window-flicker {
  0%, 100% { opacity: 0.35; }
  40% { opacity: 0.85; }
  70% { opacity: 0.5; }
}

@media (max-width: 720px) {
  .cp-map { min-height: 70vh; }
  .cp-hotspot-label { font-size: 0.58rem; max-width: 5.5rem; }
  .cp-visited { text-align: left; }
  .cp-stats { justify-content: flex-start; }
}
"""
