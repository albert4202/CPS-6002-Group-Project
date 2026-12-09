
"""Shared form validation helpers."""


def clean_text(data, field):
    """Return a form value with surrounding whitespace removed."""
    return (data.get(field) or "").strip()


def check_length(errors, field, value, label, minimum, maximum):
    """Add a validation error if a value is outside its allowed length."""
    if len(value) < minimum:
        if minimum == 1:
            errors[field] = f"{label} is required."
        else:
            errors[field] = (
                f"{label} must be at least {minimum} characters."
            )
    elif len(value) > maximum:
        errors[field] = f"{label} must be at most {maximum} characters."
