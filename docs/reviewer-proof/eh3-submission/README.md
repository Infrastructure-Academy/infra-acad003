# An Infrastructure Odyssey — author review submission

This package is prepared for benchmark review against the Musée Guimet virtual exhibition.

## 2D plan

- `eh3-2d-site-plan.png` — rendered architect-facing site plan.
- `eh3-2d-site-plan.html` — editable source for the plan.
- `render_plan.py` — deterministic render script.

The plan shows the 32 m × 40 m concept envelope, south arrival gate, central Zero Court, Planetary Engine host, twelve relay positions, highlighted Tree threshold, and Tree Hall with five Web stations. It is a concept coordination plan, not a construction drawing.

## 3D digital twin

- Public authoritative route: https://www.infrastructure-academy.com/eh3/
- Production source: `Infrastructure-Academy/infra-acad003`, GitHub Pages `/docs`.
- Implemented source scene: `/home/ubuntu/the-reality-engine/client/src/pages/EH3Standalone.tsx`.

The 3D route is a browser Three.js scene with an arrival gate, connected Zero Court, twelve relay doorways, Tree threshold, Tree Hall, five Web stations, touch look, hold-to-move, guided route, mini-map teleport fallback, and saved scene progress.

## Review question

Please review whether the plan and public 3D scene provide sufficient spatial, interaction, interpretive, accessibility, and production detail for a museum-grade digital exhibition benchmark. The target comparison is Musée Guimet / Socle Collections, *La Chine des porcelaines*.
