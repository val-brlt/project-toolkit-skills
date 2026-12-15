# Visual quality, design system and anti-AI-slop review

Apply this reference to new/changed UI. It supplements `document-formats.md`; its existing UX contract schema, delivery model and validators remain unchanged. Follow shared versioning and the orchestrator's approval gates. Instructions are in English; user-facing boards, gallery UI, rationale and human-readable token descriptions are in French.

## 1. Product-specific design before decoration

Read approved product context, audience, workflows, target platforms, density/usage constraints, existing UI and future navigation implications. Choose hierarchy by task importance and usage frequency. Make low-fidelity layouts in scratch before adding visual style. Use existing approved brand guidance if available.

For a new visual identity or explicitly approved redesign, show two or three distinct, comparable directions on the same representative surface, with palette, type, density, information hierarchy, component shapes and a short rationale. Use `frontend-design` and relevant Impeccable shaping guidance. A moodboard may be an HTML board with local examples, references and swatches; do not require image generation or internet access. If references are used, note their source, use them as inspiration rather than copying, and never depend on remote resources in final mockups. Explain trade-offs and request explicit selection or requested adjustments before high-fidelity work. If the user already approved an identity, reuse it without a redundant gate.

## 2. Lightweight shared visual system

Use `design-system-management` to capture actual approved conventions rather than generating a generic component catalogue. Preserve the existing canonical location. For a new MVP use `<DOCS_ROOT>/ux/DESIGN-GUIDELINES.md` and `<DOCS_ROOT>/ux/DESIGN-TOKENS.json`. If the project has an authoritative equivalent, reuse it and link it instead of creating competing systems; follow reviewed migration and history rules. For scope-specific designs, reference the shared system from `UX-SUMMARY.md` using relative links. Keep drafts and experiments under scratch; promote only the values approved through the direction and gallery review. Do not overwrite a historical design baseline or silently restyle unchanged approved screens.

`DESIGN-GUIDELINES.md` is a concise French reference: product intent, chosen visual direction and rationale, hierarchy and density, navigation patterns, reusable components and their variants/states, responsive behavior, accessibility and motion conventions, and justified exceptions. Link to the tokens and approved gallery. Do not repeat the full UX contract.

`DESIGN-TOKENS.json` is the machine-readable source for approved visual values (not behavior). Use a small, consistent object of semantic tokens; reuse any existing approved token format, otherwise use the following **illustrative** shape (values are examples, not defaults or a palette recommendation):

```json
{
  "schemaVersion": 1,
  "tokens": {
    "color": {"background": "#FFFFFF", "text": "#17232A", "actionPrimary": "#145A64", "onActionPrimary": "#FFFFFF"},
    "typography": {"familyBody": "system-ui, sans-serif", "sizeBody": "1rem", "lineHeightBody": 1.5},
    "spacing": {"small": "0.5rem", "medium": "1rem"},
    "radius": {"control": "0.25rem"},
    "border": {"width": "1px"},
    "shadow": {"overlay": "none"},
    "motion": {"durationFast": "120ms"}
  }
}
```

Record actual semantic colors (including feedback and focus where used), typography/weights, spacing, radii, borders, elevation and motion as applicable. Add layout/breakpoint values when approved. Use explicit units and real values, not placeholders. CSS custom properties should implement these tokens consistently; include local font assets only if available and permitted, with reliable fallbacks. Avoid gratuitous token proliferation and production framework choices. Parse JSON and compare with the gallery's actual CSS/appearance before finalizing. The current UX validator is independent of this supplemental check. Link the visual reference from the summary; do not add unsupported fields to `UX-CONTRACT.json`.

## 3. Impeccable integration without duplicate documentation

Use the locally installed `impeccable` guidance and relevant references for shaping/new work, critique, audit and targeted correction. Follow actual installed command syntax. Impeccable reads product/design context (`PRODUCT.md`, `DESIGN.md` and possible companion files); `PROJECT.md`, approved functional scope and the existing visual system remain the project's canonical inputs. Reuse an existing Impeccable context if present, checking it against approved facts. If the installed tool needs native context for this mockup, prepare derived context in the isolated scratch project, following its supported context resolution; do not assume a custom `DESIGN-TOKENS.json` is understood by its detector. Never invent audience, brand or implementation facts, overwrite production context or generate competing permanent root documents automatically. If native context cannot be loaded for the target, provide the approved context directly to the qualitative review, attempt supported detector scans, and disclose which context-dependent checks were unavailable.

Use the external skills as complementary guidance: `frontend-design` for distinctive visual craft, `design-system-management` for consistency, `design-critique` for usability, Impeccable for visual specificity and evidence-based audit. Do not automatically install a plugin, enable hooks, call unrelated external services or change production code. Keep audit snapshots, derived context and temporary assets in scratch, not in the final gallery. If an installed skill requires a separate manual action, tell the user rather than pretending it was invoked. No fabricated reports or scores.

## 4. Review the actual HTML, not just its source

Open the gallery in a browser; use available browser tools or a locally served preview if needed. Review representative screens and states at the device sizes supported by the product (e.g. 1440, 768, 390 CSS px for a general responsive web product, plus intermediate widths). Do not invent a mobile product requirement for a desktop-only scope: record agreed limitations. Check the flow with realistic French copy and representative content including long text and empty, loading, error, success and disabled states where applicable. Test main actions, keyboard navigation, focus order/visibility, semantic headings and controls, labels, feedback, overflow/reflow and reduced motion. Aim for WCAG AA on applicable web interfaces: ordinary text 4.5:1 contrast, large text 3:1, non-text UI contrast where required; aim for comfortable touch targets (44 CSS px when appropriate), and distinguish design targets from formal conformance claims. Check actual colors and rendered geometry, not estimated scores. Real user testing is separate; never claim it was performed unless it was.

Use `design-critique` and Impeccable `critique` and `audit` as applicable to the rendered gallery. Attempt a deterministic scan against the actual scratch preview. Locate the installed `impeccable/SKILL.md` and run its bundled launcher with `detect <preview-path>` from the preview project directory. Use `sh` with the Unix launcher or the `.cmd` launcher on Windows. A locally served URL can also be scanned if browser review is available. Do not silently trigger an installation or network download. Follow the installed skill's review orchestration where supported, including any required independent review and degraded-mode reporting. A source scan complements but does not substitute for inspecting rendered design. If browser or detector checks cannot run, record the exact limitation and the verification actually performed; do not claim that missing checks passed. Do not treat automated findings as approval or proof of accessibility.

## 5. Anti-AI-slop quality floor

Assess whether the interface looks like it was intentionally designed for this audience and product, rather than being interchangeable with a generic AI-generated template. Check and correct:

- Generic composition: unnecessary card grids, card nesting, repetitive icon tiles, oversized headings or landing-page decoration on working tools. Choose layouts and density that support the task.
- Arbitrary aesthetics: unmotivated gradients, glow, blur, excessive rounding/shadows, stray colors, default type or multiple competing accents. Keep intentional choices that fit the approved identity; these patterns are not automatically forbidden by the orchestrator (respect applicable external skill guidance and explain conflicts).
- Weak hierarchy: unclear primary action, competing controls, unaligned elements, inconsistent spacing, typography that fails at real content lengths, and decorative elements with no function.
- Placeholder product thinking: fabricated metrics, generic marketing copy, fake testimonials, fake controls, invented features, misleading future functionality and repetitive filler. Use clearly mock data grounded in the approved product domain.
- Fragile UI: inconsistent components, inaccessible color-only feedback, nonfunctional controls, overflow, mobile layouts that hide core actions, motion without purpose and missing interaction states.
- Design drift: compare the rendered preview with the approved direction, semantic tokens, recurring patterns, earlier approved surfaces and actual use case.

Prioritize defects by user harm and quality impact. Fix substantive problems before presenting the gallery, then rerun the affected checks; use targeted Impeccable refinements such as `distill`, `polish` or other applicable installed playbooks only when justified. Document intentional exceptions, remaining limitations and review status in scratch. Do not rewrite approved behavior or an established identity just to satisfy a heuristic. Do not claim the design is AI-slop-free based only on a detector; qualitative review and the user's explicit approval remain necessary.

## 6. Visual approval is a hard gate

The orchestrator's step 3 owns the actual user-facing request and stop condition. Present the real working HTML path, describe how to test it, and explicitly ask in French to validate the maquettes or write requested modifications. A new direction approval is not gallery approval; a critique score is not gallery approval. No final promotion before explicit feedback. Repeat the same request after each material revision. Approve only the shown revision and approved scope; final documentation links to exactly those visuals and tokens. Existing unchanged approved galleries do not require a fresh review solely to add release records or documentation.

## 7. Prepare the implementation verification handoff

For new or materially changed UI, make the approved UX reproducible enough for a later agent to inspect the running application against it. Before visual approval, establish only relevant verification expectations from the approved functional scope and the reviewed design. Preserve these in the existing gallery, UX contract, summary and shared design-system files according to their respective roles; link rather than duplicate. No separate mandatory verification document or schema extension.

- Use stable FEAT/FLOW/SCREEN/ACT references and canonical HTML anchors to locate the relevant approved visual example and observable outcomes. Make important states reachable through the gallery's existing interactions or explain briefly how to reproduce them. Record relevant starting conditions and representative synthetic content where needed; never include real credentials or personal data.
- Identify applicable device/viewport expectations, responsive behavior, interaction success and failure states, and accessibility requirements (e.g. keyboard operation, focus and error feedback). Distinguish approved constraints from illustrative examples and unresolved requirements; do not invent numerical thresholds or new supported devices.
- Keep semantic tokens, shared component conventions and intentional visual exceptions discoverable. Identify meaningful UX invariants, not arbitrary screenshot tolerances or pixel-perfect reproduction of an illustrative mockup. Do not mandate production DOM IDs, selectors, test frameworks or implementation details.

The later architecture and planning phases use these references to decide appropriate verification capabilities and actionable acceptance criteria. Production verification belongs to development: use the real local/test application, exercise relevant journeys and states, capture comparable rendered evidence where useful, review responsive/accessibility and design-system consistency, and apply the relevant design critique and Impeccable checks. Prefer existing browser and testing tools; missing runtime evidence or unavailable checks must be reported, not treated as successful mockup validation.

Material deviations from approved behavior or design require the corresponding functional/UX decision and review, not silent redesign. The development workflow owns the implementation-preview and human approval gate for significant visual changes. Mockup approval, source scans and screenshots alone never prove the production UI works or is accessible.

For unchanged approved UI, reuse the existing references and record genuine gaps only when relevant to the affected work. Entirely no-UI scopes do not require this handoff. Do not run production implementation, provision test infrastructure or publish tickets during UX.

## 8. Build and review the gallery (workflow step 2)

Follow the preceding visual-quality guidance.

- **New project / explicit redesign:** explore 2–3 genuinely different, product-appropriate artistic directions with comparable visual samples and short rationales (e.g. an offline HTML direction board in scratch). Ask the user to approve a direction or specify changes; stop before building the full high-fidelity gallery. Skip this gate only when a sufficiently specific direction has already been explicitly approved for the scope. Do not force a moodboard or a refonte on an established project.
- **Existing project:** reuse the approved visual system, adapt only the impacted patterns, and ask for approval before any intentional global design-system change that affects already approved surfaces.
- Establish or extend the lightweight visual system in scratch with `design-system-management`. Use semantic tokens and the actual CSS; plan responsive behavior for target devices and accessibility from the beginning.

Build a **real, offline-capable HTML/CSS/JavaScript gallery** under the same scratch scope's `preview/`. Use stable `id="SCREEN-001"` containers and `href="#SCREEN-001"` navigation, meaningful in-memory clicks/forms/states and French copy. Apply `frontend-design` and the relevant Impeccable new-work guidance before editing. Images and inspiration boards may support design exploration but cannot replace the functional HTML gallery.

- **First design:** create the approved scope's screens and journeys.
- **Modification:** inventory the existing gallery, local assets and approved contracts that reference it. Start the preview from a copy of that gallery and its assets; change only approved new/modified behavior. Retain unchanged screen containers, anchors, navigation and assets wherever the same canonical files will be replaced. Reused screens hosted in other approved galleries keep their existing links. Retained context adds no new feature coverage or approval claim.
- **Historical baseline:** when an existing gallery must remain immutable, prepare a distinct scope-specific UX location in the reviewed manifest, with its contract and new gallery together; retain links to the original gallery for reused screens.

Review actual rendered pages and important states using `design-critique` and Impeccable `critique`/`audit`; attempt deterministic detector scans against the preview and a local rendered URL where appropriate. Correct material findings, retest affected journeys, and keep a concise review record in scratch. Report any unavailable check or degraded review explicitly. No critical accessibility, interaction or design-quality blocker may be silently waived. Do not mistake a clean scan for human approval or real user testing.

Prepare the implementation verification references described in [section 7](#7-prepare-the-implementation-verification-handoff) before the visual approval gate. Present any consequential UX expectations with the gallery; do not introduce new approved behavior after that review.

**Done:** the complete resulting gallery works offline, all retained references resolve, the visual review covers affected journeys, and the approved design system is reflected in the preview. Screen removals or asset changes affecting an approved reference require an explicit reviewed decision.
