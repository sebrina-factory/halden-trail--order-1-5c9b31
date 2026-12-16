# Mold: Halden Trail

Goal: Automate return and refund processing while adhering to policy, handling exceptions, and requiring team approval for high-value refunds.

## Success measures

- At least 70% of routine tickets closed without human intervention
- Zero refunds that break the policy

## Approval

Above 15000 cents (exclusive) waits for approval in `refund-approvals`. Source: change:halden-change-1

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | We sell outdoor gear online and get about 400 return and refund requests a week. We want software that reads each request, checks the order, applies our returns policy, refunds or offers credit or an exchange, asks the customer when something is missing, and passes the odd ones to my team. Any refund over our approval limit needs one of us to approve it in our team chat first. Every decision should say which part of the policy it rests on. We measure success by how many routine tickets close without my team touching them, with zero refunds that break the policy. | order |
| R1 | Unused items in original condition returned within 30 days of delivery (day 0 is delivery day) | Issue full refund to original payment method | ask:ivy#13 |
| R2 | Unused items returned on day 31 to day 60 | Issue store credit or exchange only | ask:ivy#11 |
| R3 | Item defective in normal use within 1 year of delivery | Offer replacement first; if out of stock or declined, refund in full | ask:ivy#14 |
| R4 | Final-sale item return requested | Deny return unless defective | ask:ivy#18 |
| R5 | Return is not due to Halden Trail error | Deduct 800 cents for label fee; do not refund original shipping | ask:tomas#8 |
| R6 | Processing refund or credit | Limit amount to price paid for items minus previous refunds | ask:tomas#9 |
| R7 | Item returned without original parts/accessories | Apply 15% deduction to that item's refund | ask:ivy#20 |
| R8 | Gift recipient return | Issue store credit only | ask:ivy#22 |
| R9 | No order number or matching email provided | Ask customer for details and take no other action | ask:ivy#16 |
| R11 | Injury/safety incident, legal threat, open payment dispute, or >3 returns in 90 days | Pass to team, make no refund decision | ask:rosa#2 |
| R12 | Partial kit return | Refund at (kit price * part list price / sum of kit list prices) | ask:ivy#19 |
| CHANGE-halden-change-1 | from now on (overrides older rules where they differ) | Our holiday returns policy starts now. Orders delivered from November 15 to December 31 get 45 days for a full refund; other orders keep 30. Store credit for late returns gets a 10% bonus on the credit amount, after the label fee. And finance wants to see more of the refunds: the approval limit drops to $150. Everything else stays the same. | change:halden-change-1 |
| R1_holiday | Unused items in original condition returned within 45 days of delivery for orders delivered from November 15 to December 31 | Issue full refund to original payment method | change:halden-change-1 |
| R2_holiday | Unused items returned on day 31 to day 60 (or after day 45 for holiday orders), store credit gets a 10% bonus on the credit amount, after the label fee | Issue store credit or exchange only, with a 10% bonus on the credit amount after the label fee | change:halden-change-1 |

## Hand to a person

- Injury or safety incident, legal threat, open payment dispute, or >3 returns in 90 days (ask:rosa#2)

## Open questions

- Confirm if '15% deduction' in R7 is calculated on the item price or the total refund amount.
