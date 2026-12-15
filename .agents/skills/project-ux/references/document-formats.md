# UX output contract — reference for Codex

Instructions here are **in English**. Generated UX summaries, HTML UI text and JSON human-readable values must be **in French**. Stable IDs, JSON property names, file names and controlled values remain English.

## Design artifacts and their roles

Follow the [UX workflow's artifact policy](../SKILL.md) for required deliverables and exceptional pattern notes. **HTML** is the approved visual/interaction example; it is offline-capable, non-production and navigable. **`UX-CONTRACT.json`** is the structured, implementation-independent UX behavior and traceability source used by later agents. **`UX-SUMMARY.md`** provides a concise overview for the user. For a scope with UI, maintain the shared **`ux/DESIGN-GUIDELINES.md`** for validated visual/interaction patterns and **`ux/DESIGN-TOKENS.json`** for actual approved visual values, or reuse existing authoritative equivalents. Follow [visual quality and anti-AI-slop guidance](visual-quality.md) for the visual system format, browser and detector review, context compatibility and approval gates. These separate artifacts supplement but do not change the UX contract schema.

Use [shared conventions](../../project-scoping/references/versioning.md) for paths, backlog, progress and re-entry. Step 2 of the UX workflow owns gallery construction and preservation; promote that exact approved result only after explicit visual approval in step 3. The paths below describe a new MVP; existing and reviewed scope-specific UX directories take precedence. Final files reference canonical HTML.

## Final file tree

```text
<DOCS_ROOT>/
├── PROJECT.md                             # existing, maintained by functional scoping
├── BACKLOG.md                             # or the existing canonical backlog
├── modules/<module>/<feature>.md           # canonical functional features
├── MVP.md                                 # indispensable global scope, independent of releases
└── ux/                                    # or existing versions/<baseline>/ux/, preserve paths
    ├── DESIGN-GUIDELINES.md               # shared visual system, UI scopes only
    ├── DESIGN-TOKENS.json                 # shared visual values, UI scopes only
    ├── UX-SUMMARY.md
    ├── UX-CONTRACT.json
    └── mockups/
        ├── index.html                    # only if new/changed UI
        ├── style.css                     # if needed by HTML
        └── app.js                        # if needed by HTML
```

Create folders and external CSS/JS files only for assets the gallery uses. Preserve version history. The design files are shared across scopes, not duplicated per release. Retain existing authoritative locations. Keep intermediate wireframes, direction boards, detector reports and working previews in scratch; do not promote them by default.

### Existing documentation

If earlier UX work includes `USER-FLOWS.md`, `SCREEN-INVENTORY.md` or per-screen Markdown files, read relevant documents as context and preserve their paths and references. Migration or removal requires an explicitly reviewed change and user approval. Do not regenerate or redesign already approved galleries merely to introduce the new visual-system artifacts; reuse approved evidence, ask only about genuinely undecided visual rules, and never invent earlier approvals.

## UX-SUMMARY.md — compact user-facing format

```markdown
---
version: mvp
status: draft
scope: MVP.md
---

# Conception UX/UI — Objectif MVP

## Objectifs et parcours principaux
<Brief description of selected tasks and journeys>

## Navigation et décisions de conception
<Overall organization and rationale for decisions not evident from the mockup>

## Maquettes validées
[Ouvrir les maquettes HTML](mockups/index.html)

## Identité visuelle et conventions partagées
<Short description of the approved direction; link the canonical design guidelines and tokens at their actual paths>

## Anticipation des évolutions futures (hors périmètre)
<Navigation implications of the product vision and future features, without new mockup screens>

## Accessibilité, limites et questions ouvertes
<Useful conventions, tests actually run, review limitations and exceptions, or state in French that no blockers remain>
```

For a scope with **unchanged UI**, replace the mockup link with a real link to the existing approved HTML. For an **entirely no-UI scope**, omit the visual identity section, retain `Maquettes validées` and explain that no mockup applies, linking the approved functional source and summarizing each user-approved `no_ui` justification; create no HTML or mockup folder and no unnecessary visual system. Its contract has empty `flows`/`screens`, one justified `no_ui` coverage record per scoped feature and only the corresponding FEAT delivery items. `status` stays `draft` until the applicable visuals or no-UI justifications are explicitly approved and validation passes, then becomes `approved`. Neither approval proves software delivery.

## UX-CONTRACT.json — required machine-readable format

Use the following schema shape. This is an *illustrative* dataset, not a claim that these features are actually in the project. Do not add behaviors or fields that were not validated.

```json
{
  "schemaVersion": 2,
  "version": "mvp",
  "status": "draft",
  "scope": "MVP.md",
  "flows": [
    {
      "id": "FLOW-001",
      "name": "Créer un projet",
      "featureIds": ["FEAT-001"],
      "screenIds": ["SCREEN-001"],
      "steps": [
        {"screenId": "SCREEN-001", "action": "Saisir la description", "result": "Le formulaire est renseigné"}
      ],
      "alternatives": ["En cas de description vide, afficher une erreur de validation"]
    }
  ],
  "screens": [
    {
      "id": "SCREEN-001",
      "name": "Création du projet",
      "featureIds": ["FEAT-001"],
      "flowIds": ["FLOW-001"],
      "change": "new",
      "mockup": "mockups/index.html#SCREEN-001",
      "states": ["initial", "validation-error", "submitting", "success"],
      "interactions": [
        {"id": "ACT-001", "trigger": "Cliquer sur Créer", "result": "Le projet est créé ou une erreur est affichée"}
      ],
      "accessibilityNotes": ["Les erreurs sont annoncées et associées au champ concerné"]
    }
  ],
  "featureCoverage": [
    {"featureId": "FEAT-001", "coverage": "covered", "screenIds": ["SCREEN-001"], "flowIds": ["FLOW-001"]}
  ],
  "delivery": {
    "scope": {"id": "mvp", "kind": "mvp", "path": "MVP.md", "feature_refs": ["FEAT-001"]},
    "items": [
      {"ref": "FEAT-001", "scope": "mvp", "decision_status": "approved", "acceptance_criteria": ["Le projet valide peut être créé"], "planned_versions": [], "development_status": "unknown", "delivery_status": "unknown", "delivered_versions": [], "evidence_refs": []},
      {"ref": "FLOW-001", "scope": "mvp", "decision_status": "approved", "acceptance_criteria": ["Le parcours de création aboutit"], "planned_versions": [], "development_status": "unknown", "delivery_status": "unknown", "delivered_versions": [], "evidence_refs": []},
      {"ref": "SCREEN-001", "scope": "mvp", "decision_status": "approved", "acceptance_criteria": ["Le formulaire présente les états validés"], "planned_versions": [], "development_status": "unknown", "delivery_status": "unknown", "delivered_versions": [], "evidence_refs": []},
      {"ref": "ACT-001", "scope": "mvp", "decision_status": "approved", "acceptance_criteria": ["La création affiche un résultat ou une erreur"], "planned_versions": [], "development_status": "unknown", "delivery_status": "unknown", "delivered_versions": [], "evidence_refs": []}
    ],
    "releases": [], "dependencies": [],
    "milestones": [{"id": "MVP", "kind": "mvp", "criteria": ["Les fonctionnalités indispensables satisfont les critères approuvés"], "status": "open", "evidence_refs": []}],
    "public_contracts": [], "stability_criteria": [], "stability_approval_ref": null
  },
  "futureConsiderations": [
    {
      "source": "BACKLOG.md",
      "item": "Phases ultérieures du projet",
      "navigationImplication": "Prévoir une navigation pouvant accueillir les nouvelles phases sans les activer dans cette version"
    }
  ]
}
```

**Required fields:** `schemaVersion` (integer `2` for new contracts, legacy `1` still accepted), `version` (stable documentation baseline ID, not software release), `status` (`draft` / `approved`), `scope` (existing canonical path relative to DOCS_ROOT), `flows`, `screens`, `featureCoverage`, `futureConsiderations` (arrays). New format `2` requires `delivery` using the shared schema. Validate the top-level envelope with [ux-contract.schema.json](ux-contract.schema.json), nested UX behavior with the UX validator and delivery invariants with the shared validator. Keep all old fields; do not rewrite approved data merely to upgrade its format.

**Flow:** `id` (`FLOW-###`), `name` (French), `featureIds`, `screenIds`, `steps` (objects with `screenId`, `action`, `result`), `alternatives` (French strings; may be empty). Flows with UI must reference at least one scoped feature and screen. Keep stable flow IDs across versions when a journey evolves.

**Screen:** `id` (`SCREEN-###`), `name`, `featureIds` and `flowIds` (only approved functional-scope connections), `change` (`new`, `modified`, `reused`), `mockup` (relative `.html#SCREEN-###` path, possibly an older approved gallery), nonempty `states`, interactions with unique `ACT-###` IDs / `trigger` / `result`, and `accessibilityNotes` (possibly empty). Exact matching HTML IDs are required. Reused paths may point to an existing approved gallery, including retained containers in the current gallery. New/modified screens point to this contract directory's promoted `mockups/index.html`, built with the workflow's preservation procedure. Prototype behavior is illustrative; JSON records approved observable behavior.

**Coverage:** one entry for **every FEAT in the canonical functional scope's `Fonctionnalités incluses` / `Évolutions des fonctionnalités existantes` sections**, whether global MVP or an approved change; none for future-only scope. Each entry has `featureId`, `coverage`, `screenIds` and `flowIds`. `covered` requires reciprocal screen/flow references; `no_ui` requires empty arrays and a meaningful **user-approved** justification; `unresolved` is draft-only and blocks approval. Coverage describes design completeness, not development or delivery.

**Delivery:** a progress item per scoped FEAT, FLOW, SCREEN and ACT. `delivery.scope.path` equals `scope`, and `feature_refs` matches functional coverage. Preserve MVP-wide journeys even when only a subset of their steps/interactions is in a release change. Change `item_refs` and slice acceptance criteria identify exactly what ships; remaining item criteria keep full delivery incomplete. UI mockups and `status: approved` never set development/delivery state. Known UX dependency edges and release-slice prerequisites are planning inputs, not a generated plan. Empty release/assignment arrays are valid, including after visual approval.

**Future considerations:** optional entries with `source` pointing to an **existing** project/roadmap source, `item`, `navigationImplication`. Choose only future/deferred needs for these entries; the backlog can also contain already-approved features outside this change. These entries cannot create current-version `FEAT-*`, screens, journeys, Issue scope or clickable future features. They preserve future-aware navigation decisions without mocking future phases.

**JSON is the authoritative UX *data* handoff**, but the approved MVP/change scope and feature cards remain the functional truth; never overwrite them merely because JSON or prototype code suggests new behavior. The `UX-SUMMARY.md` summarizes instead of duplicating fields, allowing the future architecture/planning skill to use the JSON without re-parsing long Markdown tables. The separate approved design tokens and guidelines are visual-system inputs for later agents; link them from the summary rather than extending this contract with unsupported fields.

## Functional refinements

Use the functional-refinement procedure in [the UX workflow](../SKILL.md) when a user decision changes behavior during design; it owns canonical updates and the corresponding approvals.

## Validation rules

From the target project root, run `python "<skill-dir>/scripts/validate_ux_docs.py" <DOCS_ROOT> --contract <contract-path>` using the directory of the installed `project-ux/SKILL.md` as `<skill-dir>`. The contract path is relative to the working directory. Legacy `--version <baseline>` is supported, including `v1`; SemVer directories are also accepted. With neither option, discover global and legacy contracts. Validate shape, coverage, IDs, dependency/delivery metadata, anchors/assets and scratch isolation. Static checks do not verify user authority, evidence contents, JavaScript behavior, design tokens or visual quality; for UI scopes open final HTML and compare against the approved preview, check token JSON and the visual system, and report tests and limitations per [visual quality guidance](visual-quality.md). For an entirely no-UI scope manually verify each justification and its explicit approval instead. Review functional edits in the scoped diff before separate commit/push permissions. Changes to approved documents/contracts or removal of historical files require an explicit reviewed diff and user approval.

## Functional refinements discovered during UX

UX review often reveals a legitimate feature change. **Do not treat the earlier scope as frozen against a new, explicit user decision.** When the user requests a new or changed behavior:

1. Identify affected FEAT, module, canonical MVP/change scope and living indexes. Explain the functional change and scope; clarify only unresolved ambiguity. **Obtain explicit functional approval before recording a change as approved.** Visual approval alone does not approve novel functional behavior.
2. For an **approved refinement to undelivered behavior**, update the affected canonical requirements/acceptance, module, MVP/change scope and relevant indexes **in place**. Keep existing historical headings and stable FEAT IDs; do not invent version sections or release assignments. Only create a FEAT for a separate concept.
3. Integrate the approved behavior into the ordinary canonical sections. Fold any redundant appendix for this same refinement into those sections and remove its duplicate paragraph/link; removing an underlying source file or affecting other references requires reviewed cleanup approval. Explain provenance in the conversation and scoped diff. Preserve the original approved `SCOPING-SUMMARY.md` unless a correction is explicitly approved.
4. Apply shared preservation rules to delivered behavior and slices. Escalate broad unresolved functional scope to `project-scoping`.
5. Update the UX gallery, `UX-CONTRACT.json` and `UX-SUMMARY.md` to match the now-approved functional scope. Reconfirm affected visuals when their design changes. Do not mark a proposal approved until its functional decision and visual review (if applicable) are explicit.

These edits are **regular canonical documentation changes**. The final documents should describe the **current accepted behavior**, not the process by which it was discovered. Do not leave contradictory old text elsewhere in the feature or module.

## Promotion and handoff (workflow step 4)

For scopes with new/changed UI, promote the **exact approved complete gallery** and assets only to the reviewed destination. For a new global MVP use `<DOCS_ROOT>/ux/mockups/`; otherwise follow the existing or reviewed scope-specific location from workflow step 2. Before replacement compare the preview with the baseline inventory: every retained screen, anchor, navigation link and local asset must still resolve. Final docs link to canonical HTML. Keep the original gallery when preserving a historical baseline.

Use the [artifact policy](../SKILL.md) and the [visual-quality reference](visual-quality.md) where applicable to create or update applicable files at their canonical locations:

```text
<DOCS_ROOT>/
└── ux/                              # or existing versions/<baseline>/ux/, reused in place
    ├── DESIGN-GUIDELINES.md          # shared approved visual/interaction conventions
    ├── DESIGN-TOKENS.json            # shared machine-readable visual values
    ├── UX-SUMMARY.md                 # concise French human-facing synthesis
    ├── UX-CONTRACT.json              # full structured planning handoff
    └── mockups/
        ├── index.html                # approved gallery, if this scope changes UI
        └── ...                       # local CSS, JS, assets
```

The tree illustrates a new MVP; do not duplicate shared design files per scope. Preserve or explicitly review historical design-system changes under the shared conventions. Promote design files that match the approved gallery; link to them from the UX summary. A previously approved shared system is reused for unchanged UI. Do not add fields to the UX contract that its current schema does not allow.

Put approved observable behavior and FEAT/FLOW/SCREEN/ACT traceability in the JSON contract. Use this reference for coverage records, delivery fields, schema and compatibility. For applicable UI, retain the approved verification references in the existing artifacts as described in the visual-quality reference; the no-UI path requires no visual verification artifacts. Reuse unchanged approved UX without reopening its approval merely to add this guidance.

Do not generate an issue per screen or invent technical solutions. Later architecture and planning combine the functional scope, this JSON contract, the approved HTML, the shared visual system and architecture decisions; the planning skill proposes vertical, testable work items and requests user approval before GitHub Issues publication.
