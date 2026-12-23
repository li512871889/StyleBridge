"""StyleBridge: one classifier under one grading standard from single labels of several pathologists."""
from .tables import (fit_table, conditional_entropy, incompatibility, compatibility_weights,
                     style_tables, forward_loss, soft_labels)

__all__ = ["fit_table", "conditional_entropy", "incompatibility", "compatibility_weights",
           "style_tables", "forward_loss", "soft_labels"]
