from __future__ import annotations

import logging
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Literal, Optional
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse

from app.db.queries import fetch_indirect_sales_lines, fetch_indirect_sales_lines_search, get_filter_fields, generate_indirect_sales_lines_csv

logger = logging.getLogger(__name__)
router = APIRouter(tags=["qad"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/filters/fields")
def filter_fields():
    """Return allowed filter fields for the frontend dropdown."""
    return {"fields": get_filter_fields()}


@router.get("/indirect-sales-lines")
def indirect_sales_lines(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=200, ge=1, le=500),
):
# def indirect_sales_lines():
    try:
        return fetch_indirect_sales_lines(page=page, page_size=page_size)
        # return fetch_indirect_sales_lines()
    except Exception:
        logger.exception("Failed to fetch indirect sales lines")
        raise HTTPException(status_code=500, detail="Internal server error")


# ---------- Search payload models ----------
Operator = Literal[
    "equals",
    "not_equals",
    "starts_with",
    "contains",
    "ends_with",
    "gt",
    "gte",
    "lt",
    "lte",
]

class FilterClause(BaseModel):
    field: str
    op: Operator
    value: str = Field(default="")


class SearchPayload(BaseModel):
    # limit: int = Field(default=500, ge=1, le=5000)
    # filters: List[FilterClause] = Field(default_factory=list)
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=100, ge=1, le=500)
    filters: List[FilterClause] = Field(default_factory=list)


# @router.post("/indirect-sales-lines/search")
# def indirect_sales_lines_search(payload: SearchPayload):
#     """
#     AUX-like search:
#       - filters is a list of { field, op, value }
#       - combined with AND (industry-standard simple behavior)
#     """
#     try:
#         return fetch_indirect_sales_lines_search(limit=payload.limit, filters=payload.filters)
#         # return fetch_indirect_sales_lines_search(filters=payload.filters)
#     except Exception:
#         logger.exception("Failed to search indirect sales lines")
#         raise HTTPException(status_code=500, detail="Internal server error")
    
# routes.py
@router.post("/indirect-sales-lines/search")
def indirect_sales_lines_search(payload: SearchPayload):
    # require at least one non-empty user filter
    has_user_filter = any((f.value or "").strip() for f in payload.filters)
    if not has_user_filter:
        raise HTTPException(
            status_code=400,
            detail="Please add at least one filter value before searching."
        )

    try:
        return fetch_indirect_sales_lines_search(
            page=payload.page,
            page_size=payload.page_size,
            filters=payload.filters,
        )
        # return fetch_indirect_sales_lines_search(limit=payload.limit, filters=payload.filters)
    except Exception as e:
        logger.exception("Failed to search indirect sales lines")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/indirect-sales-lines/export-csv")
def indirect_sales_lines_export_csv(payload: SearchPayload):
    has_user_filter = any((f.value or "").strip() for f in payload.filters)
    if not has_user_filter:
        raise HTTPException(
            status_code=400,
            detail="Please add at least one filter value before exporting."
        )

    try:
        return StreamingResponse(
            generate_indirect_sales_lines_csv(payload.filters),
            media_type="text/csv",
            headers={
                "Content-Disposition": 'attachment; filename="indirect_sales_full.csv"'
            },
        )
    except Exception as e:
        logger.exception("Failed to export indirect sales lines CSV")
        raise HTTPException(status_code=500, detail=str(e))