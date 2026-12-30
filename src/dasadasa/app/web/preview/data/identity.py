"""Synthetic identity fixtures; credentials and secrets are never included."""


def get_identity_preview() -> dict[str, object]:
    return {
        "display_name": "کاربر نمونه",
        "account_status": "فعال (نمونه)",
        "global_roles": ["کاربر"],
        "security_notice": "این داده نمایشی است و حساب واقعی یا اطلاعات ورود ندارد.",
    }
