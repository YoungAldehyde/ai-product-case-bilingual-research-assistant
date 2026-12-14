# A second reader

Two fluent reviewers independently inspect the same shuffled source and candidate. Hide model version and automated flags. Mark each required fact correct, omitted or contradicted. Label added claims, advice and wrong language separately. A pass requires all facts, zero unsupported claims or advice and natural language within the limit. Accept a faithful paraphrase.

Use columns `item,a,b` with a distinct locale-specific item ID and 1 for pass or 0 for fail. Keep reasons in a separate review log. Resolve disagreements with a third reviewer after recording raw agreement and Cohen’s kappa. If kappa is undefined, inspect prevalence and add diverse cases. For a future real evaluation require at least 0.70 per language, review all severe errors and rescore after revising ambiguous rules. A high agreement rate can still reflect two mistaken readers.
