from collections.abc import Callable
from typing import Any

from fastapi import APIRouter as FastAPIRouter
from fastapi.types import DecoratedCallable


class APIRouter(FastAPIRouter):
    """Support both trailing and non-trailing slash paths for each route."""

    def api_route(
        self,
        path: str,
        *,
        include_in_schema: bool = True,
        **kwargs: Any,
    ) -> Callable[[DecoratedCallable], DecoratedCallable]:
        if path.endswith("/"):
            path = path[:-1]

        add_primary_path = super().api_route(
            path,
            include_in_schema=include_in_schema,
            **kwargs,
        )
        add_alternate_path = super().api_route(
            f"{path}/",
            include_in_schema=False,
            **kwargs,
        )

        def decorator(func: DecoratedCallable) -> DecoratedCallable:
            add_alternate_path(func)
            return add_primary_path(func)

        return decorator

