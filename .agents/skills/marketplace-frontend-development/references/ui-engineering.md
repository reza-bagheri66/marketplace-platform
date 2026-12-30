# Frontend UI Engineering Standards

> Status: Working draft v0.1 — practical guidance pending project-owner review. No UI library, CSS framework, component toolkit, or design system is selected here.

## 1. Purpose

Provide implementation guidance for screens, components, forms, navigation, responsive behavior, and user feedback across Marketplace client experiences.

Follow approved product requirements and any established repository conventions. Do not treat this reference as authority to invent product behavior.

## 2. Component Design

Components should have clear responsibilities and predictable inputs/outputs.

Guidance:
- Keep components focused on a coherent presentation or interaction responsibility.
- Separate reusable visual primitives from product-specific workflows.
- Keep transport and domain coordination out of low-level presentation components.
- Avoid deeply nested conditional rendering that obscures behavior.
- Prefer explicit props and typed interfaces where the selected stack supports them.
- Avoid speculative abstraction and premature component generalization.
- Keep shared components accessible and document meaningful behavior.

Do not introduce a new component library or design system without checking existing project decisions and obtaining approval when it changes project standards.

## 3. Screen and Journey States

For data-driven screens, consider the states relevant to the use case:
- Initial/loading.
- Loaded with content.
- Empty/no results.
- Validation error.
- Recoverable request error.
- Permission denied.
- Unavailable or stale data.
- Pending or in-progress operation.
- Confirmed success.
- Conflict or action requiring user attention.

Do not display success before receiving authoritative confirmation for consequential server operations.

Avoid blank screens and ambiguous spinners. Explain what the user can do next when an error is recoverable.

## 4. Forms and Input

Forms should:
- Clearly label fields and required inputs.
- Explain expected formats and constraints.
- Preserve user input when validation or transient network failures occur.
- Associate errors with the relevant fields.
- Prevent accidental duplicate submission where appropriate.
- Provide clear pending and completion feedback.
- Avoid relying on placeholder text as the only label.
- Avoid silently changing user-entered values.

Client-side validation is for usability. The backend remains authoritative for domain rules, permissions, and data integrity.

Do not invent validation constraints, defaults, or normalization rules that are not in product/API documentation.

## 5. Interaction and Feedback

- Make interactive elements visibly identifiable.
- Provide feedback for actions and state changes.
- Prevent accidental repeated actions for operations where duplicate execution is harmful.
- Confirm destructive user actions when the approved product flow requires it.
- Do not add confirmation steps that materially alter an approved workflow without review.
- Keep keyboard focus visible and logical.
- Ensure dialogs and menus have predictable focus behavior.
- Support keyboard operation for essential journeys.
- Avoid color as the only signal for status or error.

## 6. Responsive and Device-Aware UI

Design and test for the device sizes and input methods required by the target experience.

Guidance:
- Avoid fixed-width layouts that break on narrow screens.
- Ensure tables and dense operational data remain usable.
- Provide appropriate touch target size and spacing.
- Avoid hover-only essential interactions.
- Consider portrait/landscape use where relevant.
- Do not assume the Business Web Suite and operational PWA have identical screen constraints.

The supported device/browser matrix must come from project requirements; do not invent a formal support commitment.

## 7. Persian, RTL, and Content

Where Persian-language support is required:
- Support right-to-left reading and navigation.
- Prefer direction-aware layout rules over hard-coded physical left/right positioning.
- Check mixed-script content such as Persian labels with Latin codes, emails, URLs, and identifiers.
- Ensure numbers, currency, dates, and phone values use approved formatting rules.
- Avoid embedding user-facing copy in implementation logic where the repository has an established localization approach.
- Do not assume a specific translation library or locale framework.

Do not invent legal, financial, calendar, or currency formatting policy.

## 8. Accessibility

Accessibility is part of implementation quality.

At minimum:
- Use semantic elements appropriate to the content and interaction.
- Provide accessible names for controls.
- Associate labels and validation messages with inputs.
- Preserve keyboard access and visible focus.
- Maintain logical focus order.
- Ensure dialogs and menus can be operated without a pointer.
- Provide text alternatives for meaningful images.
- Use sufficient visual distinction for text and controls.
- Do not convey essential status only through color, sound, or animation.
- Respect reduced-motion preferences when the chosen platform supports them.

Use automated accessibility checks as support, not as a substitute for keyboard and assistive-technology review on critical journeys.

No formal conformance level or accessibility audit standard is declared by this draft; follow any later approved project standard.

## 9. Visual Consistency

- Reuse established typography, spacing, color, and interaction patterns when they exist.
- Avoid introducing one-off visual styles without a reason.
- Keep business-critical data hierarchy clear.
- Distinguish primary and secondary actions.
- Make financial and inventory values legible and avoid misleading emphasis.
- Do not fabricate brand colors, tokens, or visual identity rules if they have not been approved.

## 10. UI Engineering Checklist

Before completing a UI task, consider:
- [ ] The screen supports the intended user journey.
- [ ] Loading, empty, error, and success states are handled.
- [ ] Forms explain constraints and preserve input where appropriate.
- [ ] Client validation does not replace backend validation.
- [ ] Essential controls are keyboard-operable.
- [ ] Focus and accessible names are meaningful.
- [ ] RTL and mixed-script content are handled where required.
- [ ] Responsive behavior is checked at relevant sizes.
- [ ] No business-critical result is presented as confirmed before server confirmation.
- [ ] No unapproved product rule or technology standard was introduced.
