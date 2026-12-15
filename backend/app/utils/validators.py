"""Input validation helpers placeholder for BorrowBack.

Future responsibility:
    Validate campus email domains, required form fields, rating bounds,
    and allowed image upload filenames/extensions.
"""


def is_valid_campus_email(email):
    """Check whether an email belongs to an accepted campus domain.

    TODO: Implement domain allowlist check (.edu, .ac.in, etc.).
    """
    raise NotImplementedError("Campus email validation is not implemented yet.")


def is_allowed_image(filename):
    """Check whether an uploaded image filename has an allowed extension.

    TODO: Validate against allowed image extensions (png, jpg, jpeg, webp).
    """
    raise NotImplementedError("Image upload validation is not implemented yet.")
