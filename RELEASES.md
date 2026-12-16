# Releases

## 1.0.0

- Sim Hours run: `01a27fd8-1ebc-7372-98ed-59c3355c9b31`, order `halden-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: calculate_refund_cap, needs_team_approval, check_handoff_condition, calculate_partial_kit_refund, validate_customer_identification
- Left out by the gate (the app uses the model for these): check_return_window, calculate_shipping_deduction, apply_incomplete_deduction
- Built at: 2026-12-16T17:26:35Z

## 1.1.0

- Sim Hours run: `01a27fd8-1ebc-7372-98ed-59c3355c9b31`, order `halden-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-16T17:31:06Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R1_holiday, R2_holiday
