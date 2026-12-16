# Review worksheet

## 01 · Invoice lookup

Original proposal in pseudocode

```text
find invoice using invoice number from request
return all fields to any signed-in agent
```

An invoice number identifies a record. What evidence supports the decision to release it? Write two rejection tests and one positive test. Explain why a client-supplied tenant field cannot establish caller identity.

## 02 · Ticket preview

The product team wants to copy a customer-provided label directly into an HTML paragraph. Identify the output context. Use the ordinary label `A & B <West>` to test that the user sees the intended text. Specify a different solution if the destination is a browser DOM text node.

## 03 · Audit trail

A proposed change records the complete request body on every failed lookup. List which fields are necessary to count denied lookups. Compare a minimal decision event with a raw request dump. Determine how investigators could correlate events without storing invoice descriptions.

## Suggested review comment

**Request changes** · The original lookup releases invoice contents across account boundaries. Check the authenticated role and tenant before returning a limited view. Keep the same outward error for missing and inaccessible invoices. Add a regression case for a valid agent in another tenant.
