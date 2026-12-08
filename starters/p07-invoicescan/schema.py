"""The shape of one extracted invoice: the schema the vision model must fill.

extract.py sends Invoice.model_json_schema() as the response schema and validates the answer with
Invoice.model_validate_json(...). Every later file reads Invoice objects or their JSON.
"""

from datetime import date  # noqa: F401  (invoice_date and due_date are date values)
from typing import Literal  # noqa: F401  (doc_type is "invoice" or "receipt")

from pydantic import BaseModel, Field  # noqa: F401


class LineItem(BaseModel):
    """One printed line of an invoice or receipt.

    Fields (task 7, step 3): description, quantity, unit_price, amount. You choose the types:
    quantity can be a decimal on a few lines (1.5 kg), and amount is quantity * unit_price as printed.
    """

    # TODO(task 7): write the four fields with their types.


class Invoice(BaseModel):
    """Everything InvoiceScan reads from one document.

    Fields (task 7, steps 3 and 4), with the names of the kit's truth.json:
    - doc_type: Literal["invoice", "receipt"] (never null)
    - seller_name, seller_gstin, invoice_number, buyer_name: text or None
    - invoice_date, due_date: date or None (a receipt has no due date; give it default=None)
    - subtotal, tax_total, total: numbers in rupees, or None
    - line_items: list[LineItem] (never null; an empty list is allowed)
    - unsure_fields: list[str], the names of the fields the model could not read with confidence
    Every field except doc_type, line_items and unsure_fields is "... | None" with a Field(description=...):
    a field the model cannot read is null, never a guess.
    """

    # TODO(task 7): write the twelve fields: doc_type, the nine nullable fields, line_items, unsure_fields.
