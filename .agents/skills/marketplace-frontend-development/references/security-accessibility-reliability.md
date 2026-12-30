# Frontend Security, Accessibility, and Reliability

> Status: Working draft v0.1 — implementation guidance pending project-owner review. Authentication, API, offline authorization, and formal accessibility standards must follow approved project contracts.

## 1. Purpose

Frontend code is an untrusted client environment. This reference provides baseline guidance for protecting user data, maintaining reliable interactions, and supporting accessible use.

It does not replace backend security controls or approve an authentication/session design.

## 2. Authentication and Session Handling

- Follow the approved authentication and session contracts.
- Do not invent token storage, refresh, rotation, logout, or session-expiry behavior.
- Do not store passwords, OTPs, secrets, or long-lived credentials in local storage or other insecure browser-accessible persistence.
- Do not expose credentials in URLs, logs, analytics, error reports, or screenshots.
- Handle session expiry and unauthorized responses predictably.
- Clear user-specific in-memory and persisted state on logout or account change according to the approved contract.
- Avoid cross-account data leakage on shared devices.

If the contract does not define a security-critical behavior, report the gap and ask for an owner decision.

## 3. Authorization and Data Exposure

- Treat all client-side role and permission information as presentation hints.
- Backend/API authorization is authoritative.
- Do not assume that hiding a button, menu item, or route protects an operation.
- Do not expose data merely because it was returned to a client.
- Minimize the amount of personal, business, financial, and operational data retained in client state.
- Avoid placing sensitive data in query strings or browser history.
- Ensure error messages do not reveal internal details or other users' data.

## 4. Browser Security

- Avoid unsafe HTML injection and evaluate any rich-text rendering path carefully.
- Treat user-generated content as untrusted.
- Avoid unsafe URL construction and open redirects.
- Use safe DOM APIs and framework-supported escaping.
- Do not disable browser security controls to make integration work.
- Follow the actual API's CSRF and cookie model.
- Do not hardcode secrets or private endpoints.
- Review third-party packages and scripts before adding them.

Do not introduce security headers or CSP policies in a way that conflicts with the deployment architecture; propose required server configuration through the appropriate owner.

## 5. Offline Storage and Service Workers

Offline storage, caches, and service workers increase the persistence and exposure of data.

For approved offline tasks:
- Store only the minimum data needed for the approved offline operation.
- Separate user/device-specific data where required.
- Do not cache authentication secrets or unrestricted API responses.
- Consider logout, account switching, device sharing, cache invalidation, and service-worker updates.
- Do not assume browser storage is encrypted or protected from local device access.
- Preserve locally confirmed work across expected connectivity failures.
- Do not delete pending work as a side effect of cache cleanup or application update.
- Use only approved synchronization and idempotency contracts.
- Surface a clear state when local work is pending, failed, or needs attention.

The platform's offline authorization, encryption, retention, multi-user/device, and recovery policies remain open unless separately approved.

## 6. Reliability and Network Behavior

- Treat network requests as fallible and potentially delayed.
- Provide appropriate pending and failure feedback.
- Prevent accidental duplicate submissions for consequential operations.
- Retry only when the operation and API contract make retry safe.
- Do not automatically replay non-idempotent writes.
- Preserve recoverable form input during transient failures.
- Handle stale data explicitly where freshness matters.
- Do not show a financial or operational action as complete until the server or approved local workflow confirms it.
- Avoid optimistic UI for irreversible or high-impact actions unless the contract defines reconciliation behavior.

## 7. Accessibility

- Use semantic controls and meaningful accessible names.
- Keep essential workflows operable by keyboard.
- Maintain visible focus and logical focus order.
- Associate field errors and status messages with the relevant controls.
- Make dialogs, menus, and dynamic updates understandable to assistive technology.
- Avoid relying only on color, sound, or animation.
- Respect reduced-motion settings where supported.
- Provide text alternatives for meaningful non-text content.

Automated checks are useful but do not replace manual evaluation of critical journeys. Follow any formal accessibility standard later approved by the project.

## 8. Privacy and Observability

- Collect and log only data needed for debugging and operations.
- Never log passwords, OTPs, access tokens, secrets, or unnecessary personal data.
- Redact sensitive values from client error reports.
- Avoid sending sensitive form values to analytics.
- Do not expose internal stack traces or raw server exceptions to end users.
- Ensure local debug tools and test fixtures do not leak real user data.

## 9. Security and Reliability Review Checklist

- [ ] Authentication behavior follows an approved contract.
- [ ] Backend authorization remains authoritative.
- [ ] No secrets or sensitive values are exposed in URLs, logs, or analytics.
- [ ] User-generated content is handled safely.
- [ ] Browser storage and caches do not retain unnecessary sensitive data.
- [ ] Logout and account switching do not expose prior-user state.
- [ ] Consequential writes are not blindly retried.
- [ ] Pending and failed operations remain understandable.
- [ ] Offline persistence does not silently discard confirmed local work.
- [ ] Essential interactions are keyboard accessible.
- [ ] Errors do not reveal private data or internal implementation details.
