"""Small, in-memory review exercise with no external services."""
from dataclasses import dataclass
from html import escape


@dataclass(frozen=True)
class Principal:
    tenant: str
    permissions: frozenset[str]


@dataclass(frozen=True)
class Invoice:
    tenant: str
    label: str
    private_note: str


def read_label(actor: Principal, invoices: dict[str, Invoice], number: str) -> str:
    item = invoices.get(number)
    if (not actor.tenant or "invoice.read" not in actor.permissions
            or item is None or item.tenant != actor.tenant):
        raise PermissionError("Invoice unavailable")
    return item.label


def preview(label: str) -> str:
    return f"<p>{escape(label)}</p>"


def audit_event(allowed: bool) -> dict[str, str]:
    if type(allowed) is not bool:
        raise TypeError("Expected an authorization decision")
    return {"event": "invoice.lookup", "outcome": "allowed" if allowed else "denied"}
