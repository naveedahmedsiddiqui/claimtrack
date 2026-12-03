"""Shared business vocabulary for the one ClaimTrack application."""
STATUSES = {
    "received": ("Received", "We will review your documents."),
    "in_review": ("In review", "A handler is reviewing your claim."),
    "approved": ("Approved", "Payment is being prepared."),
    "paid": ("Paid", "No further action is required."),
}
