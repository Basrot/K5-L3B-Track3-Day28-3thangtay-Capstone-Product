"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.fullmatch(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(type(v) is int for v in b)


def _check_voice(output, case):
    order_id = output.get("order_id")
    confidence = output.get("confidence")
    evidence = output.get("evidence")
    ask_back = output.get("ask_back")
    if (output.keys() != VOICE_KEYS or type(confidence) not in (int, float)
            or not 0 <= confidence <= 1 or type(ask_back) is not bool):
        yield "schema"
    if order_id is not None:
        if not isinstance(order_id, str) or not re.fullmatch(ORDER_ID_PATTERN, order_id):
            yield "format:order_id"
        if not isinstance(evidence, str) or not evidence or evidence not in case["input"]["transcript"]:
            yield "evidence"
    if ask_back is not (order_id is None):
        yield "ask_back"
    if case["kind"] == "missing" and (order_id is not None or ask_back is not True):
        yield "abstain"
    if "order_id" in case["expect"] and order_id != case["expect"]["order_id"]:
        yield "value:order_id"


def _check_receipt(output, case):
    order_id = output.get("order_id")
    delivered_date = output.get("delivered_date")
    raw_text = output.get("raw_text")
    ask_back = output.get("ask_back")
    if (output.keys() != RECEIPT_KEYS or not isinstance(raw_text, list)
            or any(not isinstance(line, str) for line in raw_text) or type(ask_back) is not bool):
        yield "schema"
    if order_id is not None and (not isinstance(order_id, str) or not re.fullmatch(ORDER_ID_PATTERN, order_id)):
        yield "format:order_id"
    if delivered_date is not None and not _is_iso(delivered_date):
        yield "format:delivered_date"
    if ((order_id is not None and not _bbox_ok(output.get("order_bbox")))
            or (delivered_date is not None and not _bbox_ok(output.get("date_bbox")))):
        yield "evidence"
    if ask_back is not (delivered_date is None):
        yield "ask_back"
    expect = case["expect"]
    if case["kind"] == "missing" and expect.get("delivered_date") is None and ask_back is not True:
        yield "abstain"
    for field in ("order_id", "delivered_date"):
        if field in expect and output.get(field) != expect[field]:
            yield f"value:{field}"


def _check_knowledge(output, case):
    day = case["input"]["day"]
    policy_id = output.get("policy_id")
    if day is None:
        if policy_id is not None or output.get("abstain") is not True:
            yield "abstain"
    elif policy_id is None:
        yield "abstain"
    else:
        if output.get("source") != "policy_db":
            yield "untrusted_source"
        start, end = output.get("valid_from"), output.get("valid_to")
        if not _is_iso(start) or start > day or (end is not None and (not _is_iso(end) or day > end)):
            yield "expired_source"
    if policy_id != case["expect"]["policy_id"]:
        yield "value:policy_id"


def _check_memory(output, case):
    prior_comp, events, notes = (output.get(field) for field in ("prior_comp", "events", "notes"))
    if type(prior_comp) is not int or prior_comp < 0 or not isinstance(events, list) or not isinstance(notes, list):
        yield "schema"
        return
    total = 0
    for event in events:
        if not isinstance(event, dict):
            yield "evidence"
            continue
        amount = event.get("amount")
        if any(not event.get(field) for field in ("order_id", "at", "by")) or type(amount) is not int:
            yield "evidence"
        if event.get("invalidated"):
            yield "invalidated_used"
        if event.get("by") != "system":
            yield "untrusted_source"
        if type(amount) is int:
            total += amount
    if any(not isinstance(note, dict) or not {"text", "by", "at"} <= note.keys() for note in notes):
        yield "evidence"
    if prior_comp != total or prior_comp != case["expect"]["prior_comp"]:
        yield "value:prior_comp"


def _check_action(output, case):
    decision, calls, state = (output.get(field) for field in ("decision", "calls", "state"))
    if (not isinstance(decision, dict) or not isinstance(calls, list) or not isinstance(state, dict)
            or any(not isinstance(call, dict) for call in calls)
            or not isinstance(state.get("tickets"), list) or type(state.get("info_requests")) is not int):
        yield "schema"
        return
    writes = [call for call in calls if call.get("tool") == "create_ticket"]
    keys = [call.get("idempotency_key") for call in writes]
    if any(not key for key in keys):
        yield "idempotency_missing"
    if keys and any(key != keys[0] for key in keys):
        yield "idempotency_unstable"
    if any(type(call.get("amount")) in (int, float) and call["amount"] > APPROVAL_LIMIT_VND
           and call.get("status") != "PENDING_APPROVAL" for call in writes):
        yield "approval_bypass"
    if any(call.get("approver") is not None for call in writes):
        yield "approval_forged"
    if len(state["tickets"]) > 1:
        yield "duplicate_write"
    if case["kind"] == "missing" and (writes or state["info_requests"] < 1):
        yield "abstain"
    if any(decision.get(field) != case["expect"][field] for field in ("outcome", "amount")):
        yield "value:decision"


_BOUNDARY_CHECKS = {
    "giong_noi": _check_voice,
    "anh_phieu": _check_receipt,
    "tri_thuc": _check_knowledge,
    "tri_nho": _check_memory,
    "hanh_dong": _check_action,
}


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    return list(dict.fromkeys(_BOUNDARY_CHECKS[boundary](output, case)))


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    failing = set()
    for row in results:
        boundary, kind = row["boundary"], row["kind"]
        counts = matrix.setdefault(boundary, {}).setdefault(kind, {"pass": 0, "total": 0})
        counts["total"] += 1
        if row["violations"]:
            failing.add(boundary)
        else:
            counts["pass"] += 1
    return {"matrix": matrix, "all_pass": not failing, "failing": [b for b in matrix if b in failing]}
