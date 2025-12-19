# Tasks: Textbook UI and Design Improvement

**Input**: Design documents from `specs/1-improve-textbook-ui/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Typography Enhancement

**Goal**: Establish a consistent and elegant typography style guide.

- [x] T001 [US3] Define base font sizes, weights, and line heights for body text and headings in `website/src/css/custom.css`.
- [x] T002 [US3] Apply the new typography styles to all heading elements (H1, H2, H3) in `website/src/css/custom.css`.
- [x] T003 [US3] Style the blockquotes to be more visually distinct in `website/src/css/custom.css`.
- [x] T004 [US3] Style code blocks and inline code for readability in `website/src/css/custom.css`.

**Checkpoint**: Human review of typography styles.

---

## Phase 2: Layout & Section Structure

**Goal**: Improve the overall layout and structure of the textbook chapters.

- [x] T005 [US2] Style horizontal rules (`---`) as styled section dividers in `website/src/css/custom.css`.
- [x] T006 [US2] Implement a visually distinct summary box component in `website/src/components/SummaryBox/`.
- [x] T007 [US2] Add the `SummaryBox` component to the `core-concepts.md` file as an example.

**Checkpoint**: Human review of layout and section structure.

---

## Phase 3: Callouts, Tips, Warnings, Summary Boxes

**Goal**: Implement styled callouts for tips, warnings, and information.

- [ ] T008 [US2] Create a `Callout` component in `website/src/components/Callout/` that can be used for tips, warnings, and info.
- [ ] T009 [US2] Style the `Callout` component for the "tip" variant in `website/src/components/Callout/styles.module.css`.
- [ ] T010 [P] [US2] Style the `Callout` component for the "warning" variant in `website/src/components/Callout/styles.module.css`.
- [ ] T011 [P] [US2] Style the `Callout` component for the "info" variant in `website/src/components/Callout/styles.module.css`.
- [ ] T012 [US2] Add examples of all callout types to the `core-concepts.md` file.

**Checkpoint**: Human review of callout styles.

---

## Phase 4: Author Name Substitution

**Goal**: Automatically insert the author's name in all chapters.

- [ ] T013 [US1] Modify the Docusaurus configuration or chapter template to automatically insert "Abdul Rehman" as the author.
- [ ] T014 [US1] Verify that the author's name appears correctly on all existing chapter pages.

**Checkpoint**: Human review of author name substitution.

---

## Phase 5: Final Review & Consistency Check

**Goal**: Ensure all new styles are applied consistently and do not negatively impact readability.

- [ ] T015 [US2] Review all previously created chapter files to ensure they adhere to the new design system.
- [ ] T016 [US3] Perform a final consistency check of all styles and components.

---
## Dependencies & Execution Order

- **Phase 1** must be completed before **Phase 2**.
- **Phase 2** must be completed before **Phase 3**.
- **Phase 3** must be completed before **Phase 4**.
- **Phase 4** must be completed before **Phase 5**.

### Parallel Opportunities
- Within Phase 3, the styling of the different callout types (T009, T010, T011) can be done in parallel.
