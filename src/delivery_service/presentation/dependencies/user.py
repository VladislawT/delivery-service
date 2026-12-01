from fastapi import Request


def get_user_id_from_cookie(request: Request) -> str | None:
    """
    Возвращает user_id из cookies.
    """
    return request.cookies.get("user_id")
