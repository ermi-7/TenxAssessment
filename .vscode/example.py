import re


def add_numbers(a: object, b: object) -> object:
    """Return the result of adding two operands using the ``+`` operator.

    This preserves the original semantics: if the operands support addition
    (for example numbers or strings), the result of `a + b` is returned.
    If the operands are not compatible, a TypeError with a clearer message
    is raised while preserving the original exception as the cause.
    """
    try:
        return a + b
    except TypeError as exc:
        raise TypeError(
            f"Cannot add operands of types {type(a).__name__} and {type(b).__name__}"
        ) from exc


def validate_email(email: str) -> bool:
    """Return True if `email` appears to be a valid email address.

    Checks performed (conservative, practical validation without external
    libraries):
    - input is a string and not empty after stripping
    - overall length <= 254 characters (practical RFC limit)
    - contains a single '@' separating local and domain parts
    - local part length <= 64 and matches allowed characters (or quoted form)
    - domain has at least one dot, no empty labels, labels length <= 63,
      labels contain only alphanumerics and hyphens and do not start/end with '-'
    - disallow consecutive dots in entire address and trailing dot in domain

    This function aims for clear, fast validation suitable for user input
    checks; it does not implement the full RFC 5322 grammar.
    """
    if not isinstance(email, str):
        raise TypeError("email must be a string")

    email = email.strip()
    if not email:
        return False
    if len(email) > 254:
        return False

    # Must contain exactly one '@'
    try:
        local, domain = email.rsplit("@", 1)
    except ValueError:
        return False

    if not local or not domain:
        return False
    if len(local) > 64:
        return False
    if email.count("@") != 1:
        return False
    if ".." in email:
        return False
    if domain.endswith("."):
        return False

    # Domain checks
    labels = domain.split(".")
    if len(labels) < 2:
        return False
    label_re = re.compile(r"^[A-Za-z0-9-]+$")
    for label in labels:
        if not label or len(label) > 63:
            return False
        if not label_re.match(label):
            return False
        if label[0] == "-" or label[-1] == "-":
            return False

    # Local part: either dot-atom of allowed chars or quoted string
    dot_atom_re = re.compile(r"^(?!\.)(?!.*\.\.)[A-Za-z0-9!#$%&'*+/=?^_`{|}~.-]+(?<!\.)$")
    quoted_re = re.compile(r'^"(?:\\.|[^"\\])*"$')
    if dot_atom_re.match(local):
        return True
    if quoted_re.match(local):
        return True

    return False
