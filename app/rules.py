"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: calculate_refund_cap ---
@helper("Cap refund amount to price paid minus previous refunds.")
def calculate_refund_cap(price_paid_cents: int, previous_refunds_cents: int) -> int:
    return max(0, price_paid_cents - previous_refunds_cents)


# --- stage: needs_team_approval ---
@helper("Check if refund amount requires team approval.")
def needs_team_approval(refund_amount_cents: int) -> bool:
    return refund_amount_cents >= 25000


# --- stage: check_handoff_condition ---
@helper("Determine if ticket must be handed off to the team.")
def check_handoff_condition(has_injury_or_safety: bool, has_legal_threat: bool, has_payment_dispute: bool, recent_returns_count: int) -> bool:
    return bool(has_injury_or_safety or has_legal_threat or has_payment_dispute or recent_returns_count > 3)


# --- stage: calculate_partial_kit_refund ---
@helper("Calculate prorated refund for partial kit return.")
def calculate_partial_kit_refund(kit_price_cents: int, part_list_price_cents: int, sum_of_kit_list_prices_cents: int) -> int:
    return (kit_price_cents * part_list_price_cents) // sum_of_kit_list_prices_cents


# --- stage: validate_customer_identification ---
@helper("Verify if customer provided sufficient identification.")
def validate_customer_identification(has_order_number: bool, has_matching_email: bool) -> bool:
    return has_order_number and has_matching_email
