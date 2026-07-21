# Business Requirements Document — Project Atlas
**Client:** Fictional Retail Co (sample data)
**Version:** 1.2
**Status:** Approved baseline

## 1. Objective
Replace the client's legacy customer account portal with a new web-based
self-service platform, reducing support ticket volume for account queries
by an estimated 30%.

## 2. In Scope
- Customer login via email + password (standard auth, no SSO)
- Account dashboard: order history, subscription status, invoices
- Self-service address and payment method updates
- Password reset flow
- Support ticket submission form, integrated with existing Zendesk instance
- Responsive web (desktop + mobile browser). No native app.

## 3. Out of Scope
- Single sign-on (SSO) / enterprise identity federation
- Native iOS/Android apps
- Multi-language support (English only for v1)
- Integration with any system other than Zendesk

## 4. Key Requirements
| ID | Requirement |
|----|-------------|
| R1 | Users can log in with email/password |
| R2 | Users can view last 12 months of order history |
| R3 | Users can update address and payment details |
| R4 | Users can reset password via email link |
| R5 | Users can raise a support ticket, synced to Zendesk |
| R6 | Platform is responsive across desktop and mobile browsers |

## 5. Timeline
- Discovery & design: 4 weeks
- Build: 10 weeks
- UAT: 2 weeks (fixed window, client resourcing confirmed)
- Go-live: End of Week 16

## 6. Commercial
- Fixed-price SoW based on scope in Sections 2–4
- Any work outside Section 2 scope requires a Change Order
- UAT window in Section 5 is resourced and billed as fixed; delays to this
  window are chargeable if caused by client-side availability
