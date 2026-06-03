from __future__ import annotations

from typing import Any, Dict, List, Tuple
from collections import defaultdict
from datetime import datetime, timedelta
# from dateutil.relativedelta import relativedelta
import logging
import csv
import io
from fastapi.responses import StreamingResponse

# from app.db.connection import openedge_connection
from app.db.connection import openedge_connection, is_transient_openedge_connection_error


logger = logging.getLogger(__name__)
POSITIVE_OPS = {"equals", "starts_with", "contains", "ends_with"}
NEGATIVE_OPS = {"not_equals"}
RANGE_OPS = {"gt", "gte", "lt", "lte"}

# -------------------------
# Allowed filter fields (safe whitelist)
# -------------------------
FILTER_FIELDS: Dict[str, str] = {
    # Header (isH)
    "DomainCode": 'isH."DomainCode"',
    "TraceCode": 'isH."TraceCode"',
    # "TraceDate": 'isH."TraceDate"',
    "CustomerCode": 'isH."CustomerCode"',
    "TraceFileName": 'isH."TraceFileName"',
    "HeaderLastModifiedDateTime": 'isH."LastModifiedDateTime"',
    "HeaderLastModifiedUser": 'isH."LastModifiedUser"',

    # Line (isl)
    "IndirectSalesID": 'isl."IndirectSalesID"',
    "IndirectSalesLineID": 'isl."IndirectSalesLineID"',
    "SalesLine": 'isl."SalesLine"',
    "StatusCode": 'isl."StatusCode"',
    "InvoiceDate": 'isl."InvoiceDate"',
    "InvoiceNumber": 'isl."InvoiceNumber"',
    "InvoiceLine": 'isl."InvoiceLine"',
    "TraceContract": 'isl."ContractCode"',                        
    # "CurrencyCode": 'isl."CurrencyCode"',
    "ItemCode": 'isl."ItemCode"',

    # IndAddress (ia)
    "IndAddressID": 'ia."IndAddressID"',
    "IndAddressCode": 'ia."IndAddressCode"',
    # "AddressName": 'ia."AddressName"',
    "AddressName": 'SUBSTRING(ia."AddressName", 1, 50)',

    # BuyingGroup (bg)
    # "BuyingGroupID": 'bg."BuyingGroupID"',
    "BuyingGroupCode": 'bg."BuyingGroupCode"',
    "BuyingGroupDescription": 'bg."BuyingGroupDescription"',

    # Item description
    "ItemDescription": 'pt."pt_desc1"',
}

# -------------------------
# Base query (TAM Excel-like columns)
# -------------------------
BASE_SQL = """
SELECT
  ia."IndAddressCode"                         AS "Indirect Address",
  /*CAST(ia."AddressName" AS VARCHAR(2000))     AS "Indirect Address Name",*/
  SUBSTRING(ia."AddressName", 1, 50) AS "Indirect Address Name",
 /*isH."TraceDate"                              AS "Trace Date",*/
  bg."BuyingGroupCode"                        AS "Buying Group",
  bg."BuyingGroupDescription"                 AS "Buying Group Description",

  isl."ItemCode"                              AS "Item",
  pt."pt_desc1"                               AS "Item Description",

  isl."SalesLine"                             AS "Line",
  /*isl."StatusCode"                            AS "StatusCode",*/
  CASE
    WHEN isl."StatusCode" = 1 THEN 'Initial'
    WHEN isl."StatusCode" = 2 THEN 'Unmatched'
    WHEN isl."StatusCode" = 4 THEN 'Match-Passed'
    WHEN isl."StatusCode" = 5 THEN 'Chargeback-Review'
    WHEN isl."StatusCode" = 6 THEN 'Approved'
    WHEN isl."StatusCode" = 8 THEN 'Rejected'
    WHEN isl."StatusCode" = 9 THEN 'Approved Dist CB'
    ELSE CAST(isl."StatusCode" AS VARCHAR(20))
END AS "Status",
  isl."InvoiceDate"                           AS "Invoice Date",
  isl."InvoiceNumber"                         AS "Invoice Number",
  isl."InvoiceLine"                           AS "Invoice Line",
  isH."CustomerCode"                          AS "Customer",

  /*isl."ShipToNumber"                          AS "Ship-To Number",*/
  /*CAST(NULL AS VARCHAR(40))                   AS "Dist Ship-To Number",*/
  isl."CustomShort3"                  AS "Dist Ship-To Number",
  isl."ShipToName"                           AS "Ship-To Name",

  /*isl."SuggestedBuyingGroup"                  AS "Trace Buying Group",*/
  /*COALESCE(isl."GroupID", gpo."GroupID")      AS "Group ID",*/

  COALESCE(isl.HIN1, ia.HIN1)                 AS "HIN",
  COALESCE(isl.GLN, ia.GLN)                   AS "GLN",
  COALESCE(isl."DEANumber", ia."DEANumber")   AS "DEA",
  COALESCE(isl."IDNGroup", ia."IDNGroup")     AS "IDN",

  /*isl."EntityCode"                            AS "Distribution Center",*/
  isl."CustomShort0"                          AS "Distribution Center",
  /*isl."ActionUser"                            AS "Action",*/
  /*COALESCE(isl."ActionUser", 'none')                   AS "Action",*/
  'None'                  AS "Action",
  isl."ActionDate"                            AS "Action Date",
  
 
  isl."PricingTier"                           AS "Pricing Tier",
  /*isl."LastModifiedUser"                      AS "Last Modified By",
  pt."pt_desc2"                               AS "Description 2",
  isl."LastModifiedDateTime"                  AS "Last Modified Date",*/

  /*ad."ad_addr"                                AS "Customer No",*/
  isl."customShort2"                                AS "Customer No",
COALESCE(isl."ShipToAddress1", ad."ad_line1") AS "Address",
COALESCE(isl."ShipToAddress2", ad."ad_line2") AS "Address 2",
COALESCE(isl."ShipToAddress3", ad."ad_line3") AS "Address 3",
  isl."ShipToZip"                             AS "Postal Code",
  isl."ShipToCity"                            AS "City",
  /*isl."ShipToCountyCode"                       AS "County",
  co_ship."CountyDescription"                 AS "County Description",*/
  isl."ShipToStateCode"                        AS "State",
  /*st_ship."StateDescription"                  AS "State Description",
  isl."ShipToCountryCode"                      AS "Country",
  ad."ad_zip"                                 AS "Postal Code",*/
  /*cn_ship."CountryDescription"                AS "Country Description",
  ad."ad_city"                                AS "City",
  /*ad."ad_county"                              AS "County",
  co_ship."CountyDescription"                 AS "County Description",
  ad."ad_state"                               AS "State",
  st_ship."StateDescription"                  AS "State Description",
  ad."ad_country"                             AS "Country",
  cn_ship."CountryDescription"                AS "Country Description"
  isl."SalesRegion"                           AS "Region",*/

  isl."BillToName"                            AS "Bill-To Name",
  isl."BillToAddress1"                        AS "Address",
  /*isl."BillToAddress2"                        AS "Address 2",
  isl."BillToAddress3"                        AS "Address 3",*/
  isl."BillToZip"                             AS "Postal Code",
  isl."BillToCity"                            AS "City",
  isl."BillToStateCode"                       AS "State",
  /*isl."BillToCountyCode"                      AS "County",
  co_bill."CountyDescription"                 AS "County Description",
  st_bill."StateDescription"                  AS "State Description",
  isl."BillToCountryCode"                     AS "Country",
  cn_bill."CountryDescription"                AS "Country Description",*/


  isl."SuggestedItem"                         AS "Trace Item",
  isl."SuggestedItemDescription"              AS "Trace Item Desc",

  isl."CurrencyCode"                          AS "Currency",
  /*CAST(NULL AS VARCHAR(40))                   AS "Description",*/

  isl."SellingQuantity"                       AS "Selling Quantity",
  isl."SellingUnitofMeasure"                  AS "Selling UM",
  isl."UnitPrice"                             AS "Unit Price",
  isl."ExtendedPrice"                         AS "Extended Price",

  isl."ContractCode"                          AS "Trace Contract",
  /*isl."DistributorContractCode"               AS "Trace Dist Contract",*/
  isl."SuggestedDistUnitPrice"                AS "Trace Dist Unit Price",
  isl."SuggestedContractUnitPrice"            AS "Trace Contract Unit Price",
  isl."SuggestedContractUOM"                  AS "Trace Contract UM",

  isl."DistAssumedChargeback"                 AS "Distributor Chargeback",
  isl."PurchasingDays"                        AS "Purchasing Days",

  isl."SuggestedContract"                     AS "Contract",
  CAST(NULL AS VARCHAR(80))                   AS "Description",
  /*isl."SuggestedDistributorContract"          AS "Distributor Contract",
  CAST(NULL AS VARCHAR(80))                   AS "Description",

  isl."EntityCode"                            AS "Entity",*/
  isl."DistributorUnitPrice"                  AS "Distributor Unit Price",
  isl."ContractUnitPrice"                     AS "Contract Unit Price",
  isl."ContractUnitofMeasure"                 AS "Contract UM",

  isl."ChargebackPerUnit"                     AS "Chargeback Per Unit",
  isl."ChargebackQuantity"                    AS "Chargeback Quantity",
  isl."ExtendedChargeback"                    AS "Extended Chargeback",
  isl."Discrepancy"                           AS "Discrepancy",
  isl."DisputeQuantity"                       AS "Dispute Quantity",

  isl."Remarks"                               AS "External Remarks",
  CAST(isl."CustomLong0" AS VARCHAR(2000))                 AS "Internal Remarks",
  CAST(isl."CustomNote" AS VARCHAR(255))                  AS "Matching Message",

  isH."TraceCode"                             AS "Trace Code"

FROM PUB."IndirectSalesLine" isl

JOIN PUB."IndirectSales" isH
  ON isH."IndirectSalesID" = isl."IndirectSalesID"
  
  

/* KEEP ROWS even if customer master missing */
LEFT JOIN PUB."ad_mstr" ad
  ON ad."ad_domain" = isH."DomainCode"
 AND ad."ad_addr"   = isl."ShipToNumber"

/* KEEP ROWS even if item master missing */
LEFT JOIN PUB."pt_mstr" pt
  ON pt."pt_domain" = isH."DomainCode"
 AND pt."pt_part"   = isl."ItemCode"

/* KEEP ROWS even if IndAddress missing */
LEFT JOIN PUB."IndAddress" ia
  ON ia."IndAddressID" = isl."IndAddressID"

/* KEEP ROWS even if BuyingGroup missing */
LEFT JOIN PUB."BuyingGroup" bg
  ON bg."BuyingGroupID" = isl."BuyingGroupID"

/* IMPORTANT: gpo join must not rely on ia.* because ia can be null now */
LEFT JOIN (
  SELECT x."IndAddressID", x."DomainCode", x."BuyingGroupID", x."GroupID", x."StartDate", x."EndDate"
  FROM PUB."IndAddressGPO" x
  WHERE COALESCE(x."IsPreferred", 0) = 1
) gpo
  ON gpo."DomainCode"   = isH."DomainCode"
 AND gpo."IndAddressID" = isl."IndAddressID"
 AND (gpo."StartDate" IS NULL OR isl."InvoiceDate" >= gpo."StartDate")
 AND (gpo."EndDate"   IS NULL OR isl."InvoiceDate" <= gpo."EndDate")

/* customer-level code -> description */
LEFT JOIN PUB."State" st_ship
  ON st_ship."StateCode" = ad."ad_state"
LEFT JOIN PUB."Country" cn_ship
  ON cn_ship."CountryCode" = ad."ad_country"
/*LEFT JOIN PUB."County" co_ship
  ON co_ship."CountyCode" = ad."ad_county"*/

/* bill-to code -> description */
LEFT JOIN PUB."State" st_bill
  ON st_bill."StateCode" = isl."BillToStateCode"
LEFT JOIN PUB."Country" cn_bill
  ON cn_bill."CountryCode" = isl."BillToCountryCode"
/*LEFT JOIN PUB."County" co_bill
  ON co_bill."CountyCode" = isl."BillToCountyCode"*/

  
  
"""

# -------------------------
# Utility: read filter as dict OR pydantic model
# -------------------------
def _get_attr_or_key(obj: Any, key: str, default: Any = None) -> Any:
    if obj is None:
        return default
    # dict-like
    if isinstance(obj, dict):
        return obj.get(key, default)
    # pydantic model / object with attributes
    return getattr(obj, key, default)

# -------------------------
# Safe WHERE builder
# -------------------------
# def build_where(filters: Any) -> Tuple[str, List[Any]]:
#     """
#     filters can be:
#       - list[dict]
#       - list[Pydantic model with .field/.op/.value]
#     """
#     clauses: List[str] = []
#     params: List[Any] = []

#     # Always-on guardrail filter (performance)
#     # clauses.append('isl."TraceDate" > ?')
#     start_date, end_date = get_previous_month_range()
#     clauses.append('isH."TraceDate" = ?')
#     # params.append('{start_date}')
#     print("searchFilter",start_date)
#     params.append(start_date)

#     # if not filters:
#     #     # return " WHERE " + " AND ".join(clauses), params
#     #     return + " AND ".join(clauses), params

#     normalized: List[Tuple[str, str, str]] = []
#     for f in filters:
#         field = (_get_attr_or_key(f, "field", "") or "").strip()

#         # IMPORTANT: support payload key "op" (your routes.py uses op)
#         op = (_get_attr_or_key(f, "op", None) or _get_attr_or_key(f, "operator", "") or "").strip()

#         value = _get_attr_or_key(f, "value", None)
#         if value is None:
#             continue
#         value = str(value).strip()

#         if not field or field not in FILTER_FIELDS:
#             continue
#         if op not in (POSITIVE_OPS | NEGATIVE_OPS | RANGE_OPS):
#             continue
#         if value == "":
#             continue

#         normalized.append((field, op, value))

#     if not normalized:
#         # return " WHERE " + " AND ".join(clauses), params
#         return "",[]

#     pos_groups: Dict[tuple, List[str]] = defaultdict(list)
#     and_terms: List[Tuple[str, str, str]] = []

#     for field, op, value in normalized:
#         if op in POSITIVE_OPS:
#             pos_groups[(field, op)].append(value)
#         else:
#             and_terms.append((field, op, value))

#     # OR groups for positive ops
#     for (field, op), values in pos_groups.items():
#         col = FILTER_FIELDS[field]

#         # equals with multiple values => IN (...)
#         if op == "equals" and len(values) > 1:
#             placeholders = ",".join(["?"] * len(values))
#             clauses.append(f"({col} IN ({placeholders}))")
#             params.extend(values)
#             continue

#         or_parts: List[str] = []
#         for v in values:
#             if op == "equals":
#                 or_parts.append(f"{col} = ?")
#                 params.append(v)
#             elif op == "starts_with":
#                 or_parts.append(f"{col} LIKE ?")
#                 params.append(f"{v}%")
#             elif op == "contains":
#                 or_parts.append(f"{col} LIKE ?")
#                 params.append(f"%{v}%")
#             elif op == "ends_with":
#                 or_parts.append(f"{col} LIKE ?")
#                 params.append(f"%{v}")

#         if or_parts:
#             clauses.append("(" + " OR ".join(or_parts) + ")")

#     # AND terms (negative + range)
#     for field, op, value in and_terms:
#         col = FILTER_FIELDS[field]
#         if op == "not_equals":
#             clauses.append(f"{col} <> ?")
#             params.append(value)
#         elif op == "gt":
#             clauses.append(f"{col} > ?")
#             params.append(value)
#         elif op == "gte":
#             clauses.append(f"{col} >= ?")
#             params.append(value)
#         elif op == "lt":
#             clauses.append(f"{col} < ?")
#             params.append(value)
#         elif op == "lte":
#             clauses.append(f"{col} <= ?")
#             params.append(value)

#     return " WHERE " + " AND ".join(clauses), params

def build_where(filters: Any) -> Tuple[str, List[Any]]:
    clauses: List[str] = []
    params: List[Any] = []

    start_date, _ = get_previous_month_range()
    print("searchFilter", start_date)

    clauses.append('isH."TraceDate" = ?')
    params.append(start_date)

    normalized: List[Tuple[str, str, str]] = []

    for f in (filters or []):
        field = (_get_attr_or_key(f, "field", "") or "").strip()
        op = (_get_attr_or_key(f, "op", None) or _get_attr_or_key(f, "operator", "") or "").strip()
        value = _get_attr_or_key(f, "value", None)

        if value is None:
            continue

        value = str(value).strip()

        if not field or field not in FILTER_FIELDS:
            continue
        if op not in (POSITIVE_OPS | NEGATIVE_OPS | RANGE_OPS):
            continue
        if value == "":
            continue

        normalized.append((field, op, value))

    pos_groups: Dict[tuple, List[str]] = defaultdict(list)
    and_terms: List[Tuple[str, str, str]] = []

    for field, op, value in normalized:
        if op in POSITIVE_OPS:
            pos_groups[(field, op)].append(value)
        else:
            and_terms.append((field, op, value))

    for (field, op), values in pos_groups.items():
        col = FILTER_FIELDS[field]

        if op == "equals" and len(values) > 1:
            placeholders = ",".join(["?"] * len(values))
            clauses.append(f"({col} IN ({placeholders}))")
            params.extend(values)
            continue

        or_parts: List[str] = []
        for v in values:
            if op == "equals":
                or_parts.append(f"{col} = ?")
                params.append(v)
            elif op == "starts_with":
                or_parts.append(f"{col} LIKE ?")
                params.append(f"{v}%")
            elif op == "contains":
                or_parts.append(f"{col} LIKE ?")
                params.append(f"%{v}%")
            elif op == "ends_with":
                or_parts.append(f"{col} LIKE ?")
                params.append(f"%{v}")

        if or_parts:
            clauses.append("(" + " OR ".join(or_parts) + ")")

    for field, op, value in and_terms:
        col = FILTER_FIELDS[field]
        if op == "not_equals":
            clauses.append(f"{col} <> ?")
            params.append(value)
        elif op == "gt":
            clauses.append(f"{col} > ?")
            params.append(value)
        elif op == "gte":
            clauses.append(f"{col} >= ?")
            params.append(value)
        elif op == "lt":
            clauses.append(f"{col} < ?")
            params.append(value)
        elif op == "lte":
            clauses.append(f"{col} <= ?")
            params.append(value)

    return " WHERE " + " AND ".join(clauses), params
 

def get_filter_fields() -> List[str]:
    """Used by /filters/fields to populate UI dropdown safely."""
    return sorted(FILTER_FIELDS.keys())


# def _rows_to_payload(cur,limit) -> Dict[str, Any]:
def _rows_to_payload(cur,page: int, page_size: int, total_rows: int) -> Dict[str, Any]:
    print(cur)
    columns = [d[0] for d in cur.description] if cur.description else []
    rows = [list(r) for r in cur.fetchall()] if columns else []
    # row = [
    #     dict(zip(columns, r))   # ✅ convert to object
    #     for r in rows
    # ]
    # rows = [list(r) for r in cur.fetchmany(500)] if columns else []
    total_pages = (total_rows + page_size - 1) // page_size if page_size > 0 else 0

    logger.info("Fetched rows: %s", len(rows))
    return {
        "columns": columns,
        "rows": rows,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total_rows": total_rows,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
        },
    }
    # return {"columns": columns, "rows": rows}



def get_previous_month_range():
    today = datetime.today()

    # First day of current month
    first_day_current_month = today.replace(day=1)

    # Last day of previous month
    last_day_prev_month = first_day_current_month - timedelta(days=1)
    # last_day_prev_month = first_day_current_month - relativedelta(months=2)

    # First day of previous month
    first_day_prev_month = last_day_prev_month.replace(day=1)

    return (
        first_day_prev_month.strftime("%Y-%m-%d"),
        # last_day_prev_month.strftime("%Y-%m-%d"),
        # first_day_prev_month.date(),
        last_day_prev_month.strftime("%Y-%m-%d"),
    )

# def fetch_indirect_sales_lines(limit: int = 4999) -> Dict[str, Any]:
# def fetch_indirect_sales_lines() -> Dict[str, Any]:
def fetch_indirect_sales_lines(page: int = 1, page_size: int = 200) -> Dict[str, Any]:
    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 1

    if page_size > 500:
        page_size = 500
    # limit = int(limit)
    # if limit < 1:
    #     limit = 1
    # if limit > 5000:
    #     limit = 5000

    start_date, end_date = get_previous_month_range()
    offset = (page - 1) * page_size
    # start_date = get_previous_month_range()
    # print(start_date,type(start_date),type(end_date))

    # sql = BASE_SQL + '\nWHERE isH."TraceDate" > ?'
    # sql = BASE_SQL + '\nWHERE isH.\"TraceDate\" = \'{start_date}\''
    sql = (BASE_SQL 
    + '\nWHERE isH.\"TraceDate\" = ?'
    + f"\nOFFSET {offset} ROWS FETCH NEXT {page_size} ROWS ONLY"
    )
    # + f"\nFETCH FIRST {limit} ROWS ONLY"
    # + '\nORDER BY isH."TraceDate" DESC'
    # + f"\nFETCH FIRST {limit} ROWS ONLY"

#     count_sql = f"""
#     SELECT COUNT(*) 
# FROM (
#   SELECT 1
#   FROM PUB."IndirectSalesLine" isl
#   JOIN PUB."IndirectSales" isH
#     ON isH."IndirectSalesID" = isl."IndirectSalesID"

#   LEFT JOIN PUB."ad_mstr" ad
#     ON ad."ad_domain" = isH."DomainCode"
#    AND ad."ad_addr"   = isl."ShipToNumber"

#   LEFT JOIN PUB."pt_mstr" pt
#     ON pt."pt_domain" = isH."DomainCode"
#    AND pt."pt_part"   = isl."ItemCode"

#   LEFT JOIN PUB."IndAddress" ia
#     ON ia."IndAddressID" = isl."IndAddressID"

#   LEFT JOIN PUB."BuyingGroup" bg
#     ON bg."BuyingGroupID" = isl."BuyingGroupID"

#   LEFT JOIN (
#     SELECT x."IndAddressID", x."DomainCode", x."GroupID", x."StartDate", x."EndDate"
#     FROM PUB."IndAddressGPO" x
#     WHERE COALESCE(x."IsPreferred", 0) = 1
#   ) gpo
#     ON gpo."DomainCode"   = isH."DomainCode"
#    AND gpo."IndAddressID" = isl."IndAddressID"
#    AND (gpo."StartDate" IS NULL OR isl."InvoiceDate" >= gpo."StartDate")
#    AND (gpo."EndDate"   IS NULL OR isl."InvoiceDate" <= gpo."EndDate")

#   LEFT JOIN PUB."State" st_ship
#     ON st_ship."StateCode" = ad."ad_state"
#   LEFT JOIN PUB."Country" cn_ship
#     ON cn_ship."CountryCode" = ad."ad_country"
#   LEFT JOIN PUB."County" co_ship
#     ON co_ship."CountyCode" = ad."ad_county"

#   LEFT JOIN PUB."State" st_bill
#     ON st_bill."StateCode" = isl."BillToStateCode"
#   LEFT JOIN PUB."Country" cn_bill
#     ON cn_bill."CountryCode" = isl."BillToCountryCode"
#   LEFT JOIN PUB."County" co_bill
#     ON co_bill."CountyCode" = isl."BillToCountyCode"
# ) t;
#     """

    
    count_sql = f"""
        SELECT COUNT(*)
        FROM PUB."IndirectSalesLine" isl
        JOIN PUB."IndirectSales" isH
        ON isH."IndirectSalesID" = isl."IndirectSalesID"
        WHERE isH."TraceDate" ='{start_date}'
        """
    

    with openedge_connection() as conn:
        cur = conn.cursor()
        # cur.execute(sql)

        cur.execute(count_sql)
        total_rows = cur.fetchone()[0]
        # cur.execute(sql,['2026-03-01'])
        cur.execute(sql,[start_date])
        # print(sql)
        # return _rows_to_payload(cur,limit)
        # return _rows_to_payload(cur)
        return _rows_to_payload(cur, page=page, page_size=page_size, total_rows=total_rows)


# def fetch_indirect_sales_lines_search(limit: int, filters: Any) -> Dict[str, Any]:
# # def fetch_indirect_sales_lines_search( filters: Any) -> Dict[str, Any]:
#     limit = int(limit)
#     if limit < 1:
#         limit = 1
#     if limit > 5000:
#         limit = 5000

#     where_sql, params = build_where(filters)
#     # sql = BASE_SQL + where_sql + f'ORDER BY isl."TraceDate"'
#     sql = BASE_SQL + where_sql + f'ORDER BY isH."TraceDate"'
#     # + f"\nFETCH FIRST {limit} ROWS ONLY"

    

#     with openedge_connection() as conn:
#         cur = conn.cursor()
#         cur.execute(sql, params)
#         return _rows_to_payload(cur,limit)
def fetch_indirect_sales_lines_search(page: int = 1, page_size: int = 500, filters: Any = None) -> Dict[str, Any]:
    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 1

    if page_size > 500:
        page_size = 500

    where_sql, params = build_where(filters)
    offset = (page - 1) * page_size

    sql = (
        BASE_SQL
        + where_sql
        # + '\nORDER BY isH."TraceDate", isl."IndirectSalesLineID"'
        + f"\nOFFSET {offset} ROWS FETCH NEXT {page_size} ROWS ONLY"
    )

    # count_sql = """
    #     SELECT COUNT(*)
    #     FROM PUB."IndirectSalesLine" isl
    #     JOIN PUB."IndirectSales" isH
    #       ON isH."IndirectSalesID" = isl."IndirectSalesID"

    #     LEFT JOIN PUB."ad_mstr" ad
    #       ON ad."ad_domain" = isH."DomainCode"
    #      AND ad."ad_addr"   = isl."ShipToNumber"

    #     LEFT JOIN PUB."pt_mstr" pt
    #       ON pt."pt_domain" = isH."DomainCode"
    #      AND pt."pt_part"   = isl."ItemCode"

    #     LEFT JOIN PUB."IndAddress" ia
    #       ON ia."IndAddressID" = isl."IndAddressID"

    #     LEFT JOIN PUB."BuyingGroup" bg
    #       ON bg."BuyingGroupID" = isl."BuyingGroupID"

    #     LEFT JOIN (
    #       SELECT x."IndAddressID", x."DomainCode", x."BuyingGroupID", x."GroupID", x."StartDate", x."EndDate"
    #       FROM PUB."IndAddressGPO" x
    #       WHERE COALESCE(x."IsPreferred", 0) = 1
    #     ) gpo
    #       ON gpo."DomainCode"   = isH."DomainCode"
    #      AND gpo."IndAddressID" = isl."IndAddressID"
    #      AND (gpo."StartDate" IS NULL OR isl."InvoiceDate" >= gpo."StartDate")
    #      AND (gpo."EndDate"   IS NULL OR isl."InvoiceDate" <= gpo."EndDate")

    #     LEFT JOIN PUB."State" st_ship
    #       ON st_ship."StateCode" = ad."ad_state"
    #     LEFT JOIN PUB."Country" cn_ship
    #       ON cn_ship."CountryCode" = ad."ad_country"
    #     LEFT JOIN PUB."County" co_ship
    #       ON co_ship."CountyCode" = ad."ad_county"

    #     LEFT JOIN PUB."State" st_bill
    #       ON st_bill."StateCode" = isl."BillToStateCode"
    #     LEFT JOIN PUB."Country" cn_bill
    #       ON cn_bill."CountryCode" = isl."BillToCountryCode"
    #     LEFT JOIN PUB."County" co_bill
    #       ON co_bill."CountyCode" = isl."BillToCountyCode"
    # """ + where_sql

    count_sql = """
    SELECT COUNT(*)
    FROM PUB."IndirectSalesLine" isl
    JOIN PUB."IndirectSales" isH
      ON isH."IndirectSalesID" = isl."IndirectSalesID"

    LEFT JOIN PUB."pt_mstr" pt
      ON pt."pt_domain" = isH."DomainCode"
     AND pt."pt_part"   = isl."ItemCode"

    LEFT JOIN PUB."IndAddress" ia
      ON ia."IndAddressID" = isl."IndAddressID"

    LEFT JOIN PUB."BuyingGroup" bg
      ON bg."BuyingGroupID" = isl."BuyingGroupID"
""" + where_sql

    # with openedge_connection() as conn:
    #     cur = conn.cursor()

    #     cur.execute(count_sql, params)
    #     total_rows = cur.fetchone()[0]
    #     # total_rows = 10000
    #     print(total_rows, sql)

    #     cur.execute(sql, params)
    #     return _rows_to_payload(cur, page=page, page_size=page_size, total_rows=total_rows)

    def _exec():
        with openedge_connection() as conn:
            cur = conn.cursor()

            cur.execute(count_sql, params)
            total_rows = cur.fetchone()[0]

            logger.info("Search total rows: %s", total_rows)

            cur.execute(sql, params)

            return _rows_to_payload(
                cur,
                page=page,
                page_size=page_size,
                total_rows=total_rows,
            )

    return _run_with_openedge_retry(_exec)
    


def generate_indirect_sales_lines_csv(filters: Any):
    where_sql, params = build_where(filters)

    sql = (
        BASE_SQL
        + where_sql
        # + '\nORDER BY isH."TraceDate", isl."IndirectSalesLineID"'
    )

    conn_ctx = openedge_connection()
    conn = conn_ctx.__enter__()
    cur = conn.cursor()

    try:
        cur.execute(sql, params)

        buffer = io.StringIO()
        writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL)

        columns = [d[0] for d in cur.description] if cur.description else []
        writer.writerow(columns)
        yield buffer.getvalue()
        buffer.seek(0)
        buffer.truncate(0)

        while True:
            batch = cur.fetchmany(1000)
            if not batch:
                break

            for row in batch:
                writer.writerow(row)

            yield buffer.getvalue()
            buffer.seek(0)
            buffer.truncate(0)

    finally:
        try:
            cur.close()
        except Exception:
            pass
        conn_ctx.__exit__(None, None, None)

def _run_with_openedge_retry(fn):
    last_error = None

    for attempt in range(2):
        try:
            return fn()
        except Exception as e:
            last_error = e
            if attempt == 0 and is_transient_openedge_connection_error(e):
                continue
            raise

    raise last_error