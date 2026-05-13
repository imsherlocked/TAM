# from __future__ import annotations

# from typing import Any
# import logging

# from app.db.connection import openedge_connection

# logger = logging.getLogger(__name__)


# # BASE_SQL = """
# # SELECT
# #   s."DomainCode",
# #   s."TraceCode",
# #   s."TraceDate",
# #   s."CustomerCode",
# #   s."TraceFileName",
# #   s."LastModifiedDateTime" AS "HeaderLastModifiedDateTime",
# #   s."LastModifiedUser"     AS "HeaderLastModifiedUser",

# #   l."IndirectSalesID",
# #   l."IndirectSalesLineID",
# #   l."SalesLine",
# #   l."StatusCode",
# #   l."InvoiceDate",
# #   l."InvoiceNumber",
# #   l."InvoiceLine",
# #   l."CurrencyCode",
# #   l."ItemCode",
# #   l."SuggestedItem",
# #   l."SuggestedItemDescription",
# #   l."SellingQuantity",
# #   l."SellingUnitofMeasure",
# #   l."UnitPrice",
# #   l."ExtendedPrice",

# #   a."IndAddressID",
# #   a."IndAddressCode",
# #   a."AddressName",
# #   a."AddressCity",
# #   a."AddressZip",

# #   st."StateCode"           AS "IndirectStateCode",
# #   st."StateDescription"    AS "IndirectStateDescription",
# #   co."CountyCode"          AS "IndirectCountyCode",
# #   co."CountyDescription"   AS "IndirectCountyDescription",
# #   cn."CountryCode"         AS "IndirectCountryCode",
# #   cn."CountryDescription"  AS "IndirectCountryDescription"

# # FROM PUB."IndirectSalesLine" l
# # JOIN PUB."IndirectSales" s
# #   ON s."IndirectSalesID" = l."IndirectSalesID"
# # LEFT JOIN PUB."IndAddress" a
# #   ON a."IndAddressID" = l."IndAddressID"
# # LEFT JOIN PUB."State" st
# #   ON st."State_ID" = a."StateID"
# # LEFT JOIN PUB."County" co
# #   ON co."County_ID" = a."CountyID"
# # LEFT JOIN PUB."Country" cn
# #   ON cn."Country_ID" = a."CountryID"
# # ORDER BY l."LastModifiedDateTime" DESC
# # """
# BASE_SQL = """
# SELECT
#   a."IndAddressCode" AS "Indirect Address",
#   a."AddressName" AS "Indirect Address Name",
#   l."BuyingGroupID" AS "Buying Group",
#   CAST(NULL AS VARCHAR(72)) AS "Description",
#   l."ItemCode" AS "Item",
#   CAST(NULL AS VARCHAR(128)) AS "Description.1",
#   l."SalesLine" AS "Line",
#   l."StatusCode" AS "Status",
#   l."InvoiceDate" AS "Invoice Date",
#   s."CustomerCode" AS "Customer",
#   l."ShipToNumber" AS "Ship-To Number",
#   CAST(NULL AS VARCHAR(40)) AS "Dist Ship-To Number",
#   l."ShipToName" AS "Ship-To Name",
#   l."SuggestedBuyingGroup" AS "Trace Buying Group",
#   l."GroupID" AS "Group ID",
#   l.HIN1 AS "HIN",
#   l.GLN AS "GLN",
#   l."DEANumber" AS "DEA",
#   l."IDNGroup" AS "IDN",
#   CAST(NULL AS VARCHAR(40)) AS "Distribution Center",
#   l."ActionUser" AS "Action",
#   l."ActionDate" AS "Action Date",
#   CAST(NULL AS VARCHAR(256)) AS "Matching Message",
#   l."PricingTier" AS "Pricing Tier",
#   l."LastModifiedUser" AS "Last Modified By",
#   CAST(NULL AS VARCHAR(72)) AS "Description.2",
#   l."LastModifiedDateTime" AS "Last Modified Date",
#   s."CustomerCode" AS "Customer No",
#   l."ShipToAddress1" AS "Address",
#   l."ShipToAddress2" AS "Address 2",
#   l."ShipToAddress3" AS "Address 3",
#   l."ShipToZip" AS "Postal Code",
#   l."ShipToCity" AS "City",
#   l."ShipToCountyCode" AS "County",
#   co_ship."CountyDescription" AS "County Description",
#   l."ShipToStateCode" AS "State",
#   st_ship."StateDescription" AS "State Description",
#   l."ShipToCountryCode" AS "Country",
#   cn_ship."CountryDescription" AS "Country Description",
#   l."SalesRegion" AS "Region",
#   l."BillToName" AS "Bill-To Name",
#   l."BillToAddress1" AS "Address.1",
#   l."BillToAddress2" AS "Address 2.1",
#   l."BillToAddress3" AS "Address 3.1",
#   l."BillToZip" AS "Postal Code.1",
#   l."BillToCity" AS "City.1",
#   l."BillToCountyCode" AS "County.1",
#   co_bill."CountyDescription" AS "County Description.1",
#   l."BillToStateCode" AS "State.1",
#   st_bill."StateDescription" AS "State Description.1",
#   l."BillToCountryCode" AS "Country.1",
#   cn_bill."CountryDescription" AS "Country Description.1",
#   l."InvoiceNumber" AS "Invoice Number",
#   l."InvoiceLine" AS "Invoice Line",
#   l."SuggestedItem" AS "Trace Item",
#   l."SuggestedItemDescription" AS "Trace Item Desc",
#   l."CurrencyCode" AS "Currency",
#   CAST(NULL AS VARCHAR(32)) AS "Description.3",
#   l."SellingQuantity" AS "Selling Quantity",
#   l."SellingUnitofMeasure" AS "Selling UM",
#   l."UnitPrice" AS "Unit Price",
#   l."ExtendedPrice" AS "Extended Price",
#   l."SuggestedContract" AS "Trace Contract",
#   l."SuggestedDistributorContract" AS "Trace Dist Contract",
#   l."SuggestedDistUnitPrice" AS "Trace Dist Unit Price",
#   l."SuggestedContractUnitPrice" AS "Trace Contract Unit Price",
#   l."SuggestedContractUOM" AS "Trace Contract UM",
#   l."DistAssumedChargeback" AS "Distributor Chargeback",
#   l."PurchasingDays" AS "Purchasing Days",
#   l."ContractCode" AS "Contract",
#   CAST(NULL AS VARCHAR(72)) AS "Description.4",
#   l."DistributorContractCode" AS "Distributor Contract",
#   CAST(NULL AS VARCHAR(72)) AS "Description.5",
#   l."EntityCode" AS "Entity",
#   l."DistributorUnitPrice" AS "Distributor Unit Price",
#   l."ContractUnitPrice" AS "Contract Unit Price",
#   l."ContractUnitofMeasure" AS "Contract UM",
#   l."ChargebackPerUnit" AS "Chargeback Per Unit",
#   l."ChargebackQuantity" AS "Chargeback Quantity",
#   l."ExtendedChargeback" AS "Extended Chargeback",
#   l."Discrepancy" AS "Discrepancy",
#   l."DisputeQuantity" AS "Dispute Quantity",
#   l."CustomNote" AS "External Remarks",
#   l."Remarks" AS "Internal Remarks",
#   CAST(NULL AS VARCHAR(256)) AS "Matching Message.1",
#   s."TraceCode" AS "Trace Code"

# FROM PUB."IndirectSalesLine" l
# JOIN PUB."IndirectSales" s
#   ON s."IndirectSalesID" = l."IndirectSalesID"
# LEFT JOIN PUB."IndAddress" a
#   ON a."IndAddressID" = l."IndAddressID"

# LEFT JOIN PUB."State"   st_ship ON st_ship."StateCode"   = l."ShipToStateCode"
# LEFT JOIN PUB."Country" cn_ship ON cn_ship."CountryCode" = l."ShipToCountryCode"
# LEFT JOIN PUB."County"  co_ship ON co_ship."CountyCode"  = l."ShipToCountyCode"

# LEFT JOIN PUB."State"   st_bill ON st_bill."StateCode"   = l."BillToStateCode"
# LEFT JOIN PUB."Country" cn_bill ON cn_bill."CountryCode" = l."BillToCountryCode"
# LEFT JOIN PUB."County"  co_bill ON co_bill."CountyCode"  = l."BillToCountyCode"

# ORDER BY l."LastModifiedDateTime" DESC
# """


# def _rows_to_dicts(columns: list[str], rows: list[tuple[Any, ...]]) -> list[dict[str, Any]]:
#     """Convert DB tuples to JSON-serializable dicts."""
#     return [{columns[i]: row[i] for i in range(len(columns))} for row in rows]


# def fetch_indirect_sales_lines(limit: int) -> dict[str, Any]:
#     """
#     Fetch indirect sales lines from OpenEdge.

#     Returns a stable shape:
#       { "count": int, "rows": [ {col: value, ...}, ... ] }
#     """
#     # limit is validated at the API layer (1..100), so formatting is safe here.
#     sql = f"{BASE_SQL}\nFETCH FIRST {limit} ROWS ONLY"

#     with openedge_connection() as conn:
#         cur = conn.cursor()
#         cur.execute(sql)

#         columns = [d[0] for d in cur.description]
#         rows = cur.fetchall()

#     # return {"count": len(rows), "rows": _rows_to_dicts(columns, rows)}
#     return {
#         "columns": columns,
#         "rows": rows,
#     }
from __future__ import annotations

from typing import List, Tuple, Dict,Any
from collections import defaultdict
from app.db.connection import openedge_connection


POSITIVE_OPS = {"equals", "starts_with", "contains", "ends_with"}
NEGATIVE_OPS = {"not_equals"}   # keep these as AND
RANGE_OPS    = {"gt", "gte", "lt", "lte"}  # keep as AND

# -------------------------
# 1) Allowed filter fields
# -------------------------
# Display label -> SQL column expression (safe whitelist)

FILTER_FIELDS = {
    # From IndirectSales header (isH)
    "DomainCode": 'isH."DomainCode"',
    "TraceCode": 'isH."TraceCode"',
    "TraceDate": 'isH."TraceDate"',
    "CustomerCode": 'isH."CustomerCode"',
    "TraceFileName": 'isH."TraceFileName"',
    "HeaderLastModifiedDateTime": 'isH."LastModifiedDateTime"',
    "HeaderLastModifiedUser": 'isH."LastModifiedUser"',

    # From IndirectSalesLine (isl)
    "IndirectSalesID": 'isl."IndirectSalesID"',
    "IndirectSalesLineID": 'isl."IndirectSalesLineID"',
    "SalesLine": 'isl."SalesLine"',
    "Status": 'isl."StatusCode"',  # filter uses underlying StatusCode
    "InvoiceDate": 'isl."InvoiceDate"',
    "InvoiceNumber": 'isl."InvoiceNumber"',
    "InvoiceLine": 'isl."InvoiceLine"',
    "CurrencyCode": 'isl."CurrencyCode"',
    "ItemCode": 'isl."ItemCode"',
    "SuggestedItem": 'isl."SuggestedItem"',
    "SuggestedItemDescription": 'isl."SuggestedItemDescription"',
    "SellingQuantity": 'isl."SellingQuantity"',
    "SellingUnitofMeasure": 'isl."SellingUnitofMeasure"',
    "UnitPrice": 'isl."UnitPrice"',
    "ExtendedPrice": 'isl."ExtendedPrice"',
    "ChargebackPerUnit": 'isl."ChargebackPerUnit"',
    "ChargebackQuantity": 'isl."ChargebackQuantity"',
    "ExtendedChargeback": 'isl."ExtendedChargeback"',
    "Discrepancy": 'isl."Discrepancy"',
    "DisputeQuantity": 'isl."DisputeQuantity"',
    "ContractCode": 'isl."ContractCode"',
    "ContractDealCode": 'isl."ContractDealCode"',
    "DistributorContractCode": 'isl."DistributorContractCode"',
    "DistributorUnitPrice": 'isl."DistributorUnitPrice"',
    "ContractUnitPrice": 'isl."ContractUnitPrice"',
    "ContractUnitofMeasure": 'isl."ContractUnitofMeasure"',
    "PricingTier": 'isl."PricingTier"',
    "EntityCode": 'isl."EntityCode"',
    "LineRemarks": 'isl."Remarks"',
    "LineLastModifiedDateTime": 'isl."LastModifiedDateTime"',
    "LineLastModifiedUser": 'isl."LastModifiedUser"',

    # From IndAddress (ia)
    "IndAddressID": 'ia."IndAddressID"',
    "IndAddressCode": 'ia."IndAddressCode"',
    "AddressName": 'ia."AddressName"',
    "AddressName2": 'ia."AddressName2"',
    "AddressStreet1": 'ia."AddressStreet1"',
    "AddressStreet2": 'ia."AddressStreet2"',
    "AddressStreet3": 'ia."AddressStreet3"',
    "AddressCity": 'ia."AddressCity"',
    "AddressZip": 'ia."AddressZip"',
    "AddressTelephone": 'ia."AddressTelephone"',
    "AddressEmail": 'ia."AddressEmail"',
    "DEANumber": 'ia."DEANumber"',
    "HIN1": 'ia.HIN1',
    "GLN": 'ia.GLN',
    "ClassOfTrade": 'ia."ClassOfTrade"',
    "FacilityType": 'ia."FacilityType"',

    # Ship-to State/County/Country (from ad_mstr join)
    "IndirectStateCode": 'ad."ad_state"',
    "IndirectStateDescription": 'st_ship."StateDescription"',
    "IndirectCountyCode": 'ad."ad_county"',
    "IndirectCountyDescription": 'co_ship."CountyDescription"',
    "IndirectCountryCode": 'ad."ad_country"',
    "IndirectCountryDescription": 'cn_ship."CountryDescription"',

    # Bill-to State/County/Country (from isl)
    "BillToStateCode": 'isl."BillToStateCode"',
    "BillToStateDescription": 'st_bill."StateDescription"',
    "BillToCountyCode": 'isl."BillToCountyCode"',
    "BillToCountyDescription": 'co_bill."CountyDescription"',
    "BillToCountryCode": 'isl."BillToCountryCode"',
    "BillToCountryDescription": 'cn_bill."CountryDescription"',
}

# FILTER_FIELDS = {
#     # From IndirectSales (s)
#     "DomainCode": 's."DomainCode"',
#     "TraceCode": 's."TraceCode"',
#     "TraceDate": 's."TraceDate"',
#     "CustomerCode": 's."CustomerCode"',
#     "TraceFileName": 's."TraceFileName"',
#     "HeaderLastModifiedDateTime": 's."LastModifiedDateTime"',
#     "HeaderLastModifiedUser": 's."LastModifiedUser"',

#     # From IndirectSalesLine (l)
#     "IndirectSalesID": 'l."IndirectSalesID"',
#     "IndirectSalesLineID": 'l."IndirectSalesLineID"',
#     "SalesLine": 'l."SalesLine"',
#     "Status": 'l."StatusCode"',  # filter uses underlying StatusCode
#     "InvoiceDate": 'l."InvoiceDate"',
#     "InvoiceNumber": 'l."InvoiceNumber"',
#     "InvoiceLine": 'l."InvoiceLine"',
#     "CurrencyCode": 'l."CurrencyCode"',
#     "ItemCode": 'l."ItemCode"',
#     "SuggestedItem": 'l."SuggestedItem"',
#     "SuggestedItemDescription": 'l."SuggestedItemDescription"',
#     "SellingQuantity": 'l."SellingQuantity"',
#     "SellingUnitofMeasure": 'l."SellingUnitofMeasure"',
#     "UnitPrice": 'l."UnitPrice"',
#     "ExtendedPrice": 'l."ExtendedPrice"',
#     "ChargebackPerUnit": 'l."ChargebackPerUnit"',
#     "ChargebackQuantity": 'l."ChargebackQuantity"',
#     "ExtendedChargeback": 'l."ExtendedChargeback"',
#     "Discrepancy": 'l."Discrepancy"',
#     "DisputeQuantity": 'l."DisputeQuantity"',
#     "ContractCode": 'l."ContractCode"',
#     "ContractDealCode": 'l."ContractDealCode"',
#     "DistributorContractCode": 'l."DistributorContractCode"',
#     "DistributorUnitPrice": 'l."DistributorUnitPrice"',
#     "ContractUnitPrice": 'l."ContractUnitPrice"',
#     "ContractUnitofMeasure": 'l."ContractUnitofMeasure"',
#     "PricingTier": 'l."PricingTier"',
#     "EntityCode": 'l."EntityCode"',
#     "LineRemarks": 'l."Remarks"',
#     "LineLastModifiedDateTime": 'l."LastModifiedDateTime"',
#     "LineLastModifiedUser": 'l."LastModifiedUser"',

#     # From IndAddress (a)
#     "IndAddressID": 'a."IndAddressID"',
#     "IndAddressCode": 'a."IndAddressCode"',
#     "AddressName": 'a."AddressName"',
#     "AddressName2": 'a."AddressName2"',
#     "AddressStreet1": 'a."AddressStreet1"',
#     "AddressStreet2": 'a."AddressStreet2"',
#     "AddressStreet3": 'a."AddressStreet3"',
#     "AddressCity": 'a."AddressCity"',
#     "AddressZip": 'a."AddressZip"',
#     "AddressTelephone": 'a."AddressTelephone"',
#     "AddressEmail": 'a."AddressEmail"',
#     "DEANumber": 'a."DEANumber"',
#     "HIN1": 'a.HIN1',
#     "GLN": 'a.GLN',
#     "ClassOfTrade": 'a."ClassOfTrade"',
#     "FacilityType": 'a."FacilityType"',

#     # From State/County/Country
#     "IndirectStateCode": 'st."StateCode"',
#     "IndirectStateDescription": 'st."StateDescription"',
#     "IndirectCountyCode": 'co."CountyCode"',
#     "IndirectCountyDescription": 'co."CountyDescription"',
#     "IndirectCountryCode": 'cn."CountryCode"',
#     "IndirectCountryDescription": 'cn."CountryDescription"',
# }


def get_filter_fields():
    # sent to frontend dropdown
    return list(FILTER_FIELDS.keys())


# -------------------------
# 2) Base SQL (Excel output)
# -------------------------
# BASE_SQL = """

# SELECT
#   ia."IndAddressCode"                          AS "Indirect Address",
#   ia."AddressName"                            AS "Indirect Address Name",
#   bg."BuyingGroupCode"                        AS "Buying Group",
#   bg."BuyingGroupDescription"                 AS "Description",

#   isl."ItemCode"                              AS "Item",
#   pt."pt_desc1"                               AS "Description",

#   isl."SalesLine"                             AS "Line",
#   isl."StatusCode"                            AS "Status",
#   isl."InvoiceDate"                           AS "Invoice Date",
#   isH."CustomerCode"                          AS "Customer",

#   isl."ShipToNumber"                          AS "Ship-To Number",
#   CAST(NULL AS VARCHAR(40))                   AS "Dist Ship-To Number",
#   isl."ShipToName"                            AS "Ship-To Name",

#   isl."SuggestedBuyingGroup"                  AS "Trace Buying Group",
#   COALESCE(isl."GroupID", gpo."GroupID")      AS "Group ID",

#   COALESCE(isl.HIN1, ia.HIN1)                 AS "HIN",
#   COALESCE(isl.GLN, ia.GLN)                   AS "GLN",
#   COALESCE(isl."DEANumber", ia."DEANumber")   AS "DEA",
#   COALESCE(isl."IDNGroup", ia."IDNGroup")     AS "IDN",

#   isl."EntityCode"                            AS "Distribution Center",
#   isl."ActionUser"                            AS "Action",
#   isl."ActionDate"                            AS "Action Date",
#   CAST(NULL AS VARCHAR(255))                  AS "Matching Message",

#   isl."PricingTier"                           AS "Pricing Tier",
#   isl."LastModifiedUser"                      AS "Last Modified By",
#   CAST(NULL AS VARCHAR(255))                  AS "Description",
#   isl."LastModifiedDateTime"                  AS "Last Modified Date",

#   ad."ad_addr"                                AS "Customer No",
#   ad."ad_line1"                               AS "Address",
#   ad."ad_line2"                               AS "Address 2",
#   ad."ad_line3"                               AS "Address 3",
#   ad."ad_zip"                                 AS "Postal Code",
#   ad."ad_city"                                AS "City",
#   ad."ad_county"                              AS "County",
#   co_ship."CountyDescription"                 AS "County Description",
#   ad."ad_state"                               AS "State",
#   st_ship."StateDescription"                  AS "State Description",
#   ad."ad_country"                             AS "Country",
#   cn_ship."CountryDescription"                AS "Country Description",
#   isl."SalesRegion"                           AS "Region",

#   isl."BillToName"                            AS "Bill-To Name",
#   isl."BillToAddress1"                        AS "Address",
#   isl."BillToAddress2"                        AS "Address 2",
#   isl."BillToAddress3"                        AS "Address 3",
#   isl."BillToZip"                             AS "Postal Code",
#   isl."BillToCity"                            AS "City",
#   isl."BillToCountyCode"                      AS "County",
#   co_bill."CountyDescription"                 AS "County Description",
#   isl."BillToStateCode"                       AS "State",
#   st_bill."StateDescription"                  AS "State Description",
#   isl."BillToCountryCode"                     AS "Country",
#   cn_bill."CountryDescription"                AS "Country Description",

#   isl."InvoiceNumber"                         AS "Invoice Number",
#   isl."InvoiceLine"                           AS "Invoice Line",

#   isl."SuggestedItem"                         AS "Trace Item",
#   isl."SuggestedItemDescription"              AS "Trace Item Desc",

#   isl."CurrencyCode"                          AS "Currency",
#   CAST(NULL AS VARCHAR(40))                   AS "Description",

#   isl."SellingQuantity"                       AS "Selling Quantity",
#   isl."SellingUnitofMeasure"                  AS "Selling UM",
#   isl."UnitPrice"                             AS "Unit Price",
#   isl."ExtendedPrice"                         AS "Extended Price",

#   isl."ContractCode"                          AS "Trace Contract",
#   isl."DistributorContractCode"               AS "Trace Dist Contract",
#   isl."SuggestedDistUnitPrice"                AS "Trace Dist Unit Price",
#   isl."SuggestedContractUnitPrice"            AS "Trace Contract Unit Price",
#   isl."SuggestedContractUOM"                  AS "Trace Contract UM",

#   isl."DistAssumedChargeback"                 AS "Distributor Chargeback",
#   isl."PurchasingDays"                        AS "Purchasing Days",

#   isl."SuggestedContract"                     AS "Contract",
#   CAST(NULL AS VARCHAR(80))                   AS "Description",
#   isl."SuggestedDistributorContract"          AS "Distributor Contract",
#   CAST(NULL AS VARCHAR(80))                   AS "Description",

#   isl."EntityCode"                            AS "Entity",
#   isl."DistributorUnitPrice"                  AS "Distributor Unit Price",
#   isl."ContractUnitPrice"                     AS "Contract Unit Price",
#   isl."ContractUnitofMeasure"                 AS "Contract UM",

#   isl."ChargebackPerUnit"                     AS "Chargeback Per Unit",
#   isl."ChargebackQuantity"                    AS "Chargeback Quantity",
#   isl."ExtendedChargeback"                    AS "Extended Chargeback",
#   isl."Discrepancy"                           AS "Discrepancy",
#   isl."DisputeQuantity"                       AS "Dispute Quantity",

#   isl."Remarks"                               AS "External Remarks",
#   CAST(NULL AS VARCHAR(2000))                 AS "Internal Remarks",
#   CAST(NULL AS VARCHAR(255))                  AS "Matching Message",

#   isH."TraceCode"                             AS "Trace Code"

# FROM PUB."IndirectSalesLine" isl WITH (NOLOCK)
# JOIN PUB."IndirectSales" isH WITH (NOLOCK)
#   ON isH."IndirectSalesID" = isl."IndirectSalesID"

# JOIN PUB."ad_mstr" ad WITH (NOLOCK)
#   ON ad."ad_domain" = isH."DomainCode"
#  AND ad."ad_addr"   = isH."CustomerCode"

# JOIN PUB."pt_mstr" pt WITH (NOLOCK)
#   ON pt."pt_domain" = isH."DomainCode"
#  AND pt."pt_part"   = isl."ItemCode"

# JOIN PUB."IndAddress" ia WITH (NOLOCK)
#   ON ia."IndAddressID" = isl."IndAddressID"

# JOIN PUB."BuyingGroup" bg WITH (NOLOCK)
#   ON bg."BuyingGroupID" = isl."BuyingGroupID"

# LEFT JOIN (
#   SELECT x."IndAddressID", x."DomainCode", x."BuyingGroupID", x."GroupID", x."StartDate", x."EndDate"
#   FROM PUB."IndAddressGPO" x WITH (NOLOCK)
#   WHERE COALESCE(x."IsPreferred", 0) = 1
# ) gpo
#   ON gpo."DomainCode"   = ia."DomainCode"
#  AND gpo."IndAddressID" = ia."IndAddressID"
#  AND (gpo."StartDate" IS NULL OR isl."InvoiceDate" >= gpo."StartDate")
#  AND (gpo."EndDate"   IS NULL OR isl."InvoiceDate" <= gpo."EndDate")

# /* NEW: customer-level code -> description (from ad_mstr fields) */
# LEFT JOIN PUB."State" st_ship WITH (NOLOCK)
#   ON st_ship."StateCode" = ad."ad_state"
# LEFT JOIN PUB."Country" cn_ship WITH (NOLOCK)
#   ON cn_ship."CountryCode" = ad."ad_country"
# LEFT JOIN PUB."County" co_ship WITH (NOLOCK)
#   ON co_ship."CountyCode" = ad."ad_county"

# /* NEW: bill-to code -> description (from IndirectSalesLine fields) */
# LEFT JOIN PUB."State" st_bill WITH (NOLOCK)
#   ON st_bill."StateCode" = isl."BillToStateCode"
# LEFT JOIN PUB."Country" cn_bill WITH (NOLOCK)
#   ON cn_bill."CountryCode" = isl."BillToCountryCode"
# LEFT JOIN PUB."County" co_bill WITH (NOLOCK)
#   ON co_bill."CountyCode" = isl."BillToCountyCode"

# """
BASE_SQL = """

SELECT
  ia."IndAddressCode"                          AS "Indirect Address",
  ia."AddressName"                            AS "Indirect Address Name",
  bg."BuyingGroupCode"                        AS "Buying Group",
  bg."BuyingGroupDescription"                 AS "Description",

  isl."ItemCode"                              AS "Item",
  pt."pt_desc1"                               AS "Description",

  isl."SalesLine"                             AS "Line",
  isl."StatusCode"                            AS "Status",
  isl."InvoiceDate"                           AS "Invoice Date",
  isH."CustomerCode"                          AS "Customer",

  isl."ShipToNumber"                          AS "Ship-To Number",
  CAST(NULL AS VARCHAR(40))                   AS "Dist Ship-To Number",
  isl."ShipToName"                            AS "Ship-To Name",

  isl."SuggestedBuyingGroup"                  AS "Trace Buying Group",
  COALESCE(isl."GroupID", gpo."GroupID")      AS "Group ID",

  COALESCE(isl.HIN1, ia.HIN1)                 AS "HIN",
  COALESCE(isl.GLN, ia.GLN)                   AS "GLN",
  COALESCE(isl."DEANumber", ia."DEANumber")   AS "DEA",
  COALESCE(isl."IDNGroup", ia."IDNGroup")     AS "IDN",

  isl."EntityCode"                            AS "Distribution Center",
  isl."ActionUser"                            AS "Action",
  isl."ActionDate"                            AS "Action Date",
  CAST(NULL AS VARCHAR(255))                  AS "Matching Message",

  isl."PricingTier"                           AS "Pricing Tier",
  isl."LastModifiedUser"                      AS "Last Modified By",
  CAST(NULL AS VARCHAR(255))                  AS "Description",
  isl."LastModifiedDateTime"                  AS "Last Modified Date",

  ad."ad_addr"                                AS "Customer No",
  ad."ad_line1"                               AS "Address",
  ad."ad_line2"                               AS "Address 2",
  ad."ad_line3"                               AS "Address 3",
  ad."ad_zip"                                 AS "Postal Code",
  ad."ad_city"                                AS "City",
  ad."ad_county"                              AS "County",
  co_ship."CountyDescription"                 AS "County Description",
  ad."ad_state"                               AS "State",
  st_ship."StateDescription"                  AS "State Description",
  ad."ad_country"                             AS "Country",
  cn_ship."CountryDescription"                AS "Country Description",
  isl."SalesRegion"                           AS "Region",

  isl."BillToName"                            AS "Bill-To Name",
  isl."BillToAddress1"                        AS "Address",
  isl."BillToAddress2"                        AS "Address 2",
  isl."BillToAddress3"                        AS "Address 3",
  isl."BillToZip"                             AS "Postal Code",
  isl."BillToCity"                            AS "City",
  isl."BillToCountyCode"                      AS "County",
  co_bill."CountyDescription"                 AS "County Description",
  isl."BillToStateCode"                       AS "State",
  st_bill."StateDescription"                  AS "State Description",
  isl."BillToCountryCode"                     AS "Country",
  cn_bill."CountryDescription"                AS "Country Description",

  isl."InvoiceNumber"                         AS "Invoice Number",
  isl."InvoiceLine"                           AS "Invoice Line",

  isl."SuggestedItem"                         AS "Trace Item",
  isl."SuggestedItemDescription"              AS "Trace Item Desc",

  isl."CurrencyCode"                          AS "Currency",
  CAST(NULL AS VARCHAR(40))                   AS "Description",

  isl."SellingQuantity"                       AS "Selling Quantity",
  isl."SellingUnitofMeasure"                  AS "Selling UM",
  isl."UnitPrice"                             AS "Unit Price",
  isl."ExtendedPrice"                         AS "Extended Price",

  isl."ContractCode"                          AS "Trace Contract",
  isl."DistributorContractCode"               AS "Trace Dist Contract",
  isl."SuggestedDistUnitPrice"                AS "Trace Dist Unit Price",
  isl."SuggestedContractUnitPrice"            AS "Trace Contract Unit Price",
  isl."SuggestedContractUOM"                  AS "Trace Contract UM",

  isl."DistAssumedChargeback"                 AS "Distributor Chargeback",
  isl."PurchasingDays"                        AS "Purchasing Days",

  isl."SuggestedContract"                     AS "Contract",
  CAST(NULL AS VARCHAR(80))                   AS "Description",
  isl."SuggestedDistributorContract"          AS "Distributor Contract",
  CAST(NULL AS VARCHAR(80))                   AS "Description",

  isl."EntityCode"                            AS "Entity",
  isl."DistributorUnitPrice"                  AS "Distributor Unit Price",
  isl."ContractUnitPrice"                     AS "Contract Unit Price",
  isl."ContractUnitofMeasure"                 AS "Contract UM",

  isl."ChargebackPerUnit"                     AS "Chargeback Per Unit",
  isl."ChargebackQuantity"                    AS "Chargeback Quantity",
  isl."ExtendedChargeback"                    AS "Extended Chargeback",
  isl."Discrepancy"                           AS "Discrepancy",
  isl."DisputeQuantity"                       AS "Dispute Quantity",

  isl."Remarks"                               AS "External Remarks",
  CAST(NULL AS VARCHAR(2000))                 AS "Internal Remarks",
  CAST(NULL AS VARCHAR(255))                  AS "Matching Message",

  isH."TraceCode"                             AS "Trace Code"

FROM PUB."IndirectSalesLine" isl
JOIN PUB."IndirectSales" isH
  ON isH."IndirectSalesID" = isl."IndirectSalesID"

JOIN PUB."ad_mstr" ad
  ON ad."ad_domain" = isH."DomainCode"
 AND ad."ad_addr"   = isH."CustomerCode"

JOIN PUB."pt_mstr" pt
  ON pt."pt_domain" = isH."DomainCode"
 AND pt."pt_part"   = isl."ItemCode"

JOIN PUB."IndAddress" ia
  ON ia."IndAddressID" = isl."IndAddressID"

JOIN PUB."BuyingGroup" bg
  ON bg."BuyingGroupID" = isl."BuyingGroupID"

LEFT JOIN (
  SELECT x."IndAddressID", x."DomainCode", x."BuyingGroupID", x."GroupID", x."StartDate", x."EndDate"
  FROM PUB."IndAddressGPO" x
  WHERE COALESCE(x."IsPreferred", 0) = 1
) gpo
  ON gpo."DomainCode"   = ia."DomainCode"
 AND gpo."IndAddressID" = ia."IndAddressID"
 AND (gpo."StartDate" IS NULL OR isl."InvoiceDate" >= gpo."StartDate")
 AND (gpo."EndDate"   IS NULL OR isl."InvoiceDate" <= gpo."EndDate")

/* NEW: customer-level code -> description (from ad_mstr fields) */
LEFT JOIN PUB."State" st_ship
  ON st_ship."StateCode" = ad."ad_state"
LEFT JOIN PUB."Country" cn_ship
  ON cn_ship."CountryCode" = ad."ad_country"
LEFT JOIN PUB."County" co_ship
  ON co_ship."CountyCode" = ad."ad_county"

/* NEW: bill-to code -> description (from IndirectSalesLine fields) */
LEFT JOIN PUB."State" st_bill
  ON st_bill."StateCode" = isl."BillToStateCode"
LEFT JOIN PUB."Country" cn_bill
  ON cn_bill."CountryCode" = isl."BillToCountryCode"
LEFT JOIN PUB."County" co_bill
  ON co_bill."CountyCode" = isl."BillToCountyCode"

"""
# BASE_SQL = """

# SELECT
#   ia."IndAddressCode"                          AS "Indirect Address",
#   ia."AddressName"                            AS "Indirect Address Name",
#   bg."BuyingGroupCode"                        AS "Buying Group",
#   bg."BuyingGroupDescription"                 AS "Description",

#   isl0."ItemCode"                              AS "Item",
#   pt."pt_desc1"                               AS "Description",

#   isl0."SalesLine"                             AS "Line",
#   isl0."StatusCode"                            AS "Status",
#   isl0."InvoiceDate"                           AS "Invoice Date",
#   isH."CustomerCode"                          AS "Customer",

#   isl0."ShipToNumber"                          AS "Ship-To Number",
#   CAST(NULL AS VARCHAR(40))                   AS "Dist Ship-To Number",
#   isl0."ShipToName"                            AS "Ship-To Name",

#   isl0."SuggestedBuyingGroup"                  AS "Trace Buying Group",
#   COALESCE(isl0."GroupID", gpo."GroupID")      AS "Group ID",

#   COALESCE(isl0.HIN1, ia.HIN1)                 AS "HIN",
#   COALESCE(isl0.GLN, ia.GLN)                   AS "GLN",
#   COALESCE(isl0."DEANumber", ia."DEANumber")   AS "DEA",
#   COALESCE(isl0."IDNGroup", ia."IDNGroup")     AS "IDN",

#   isl0."EntityCode"                            AS "Distribution Center",
#   isl0."ActionUser"                            AS "Action",
#   isl0."ActionDate"                            AS "Action Date",
#   CAST(NULL AS VARCHAR(255))                   AS "Matching Message",

#   isl0."PricingTier"                           AS "Pricing Tier",
#   isl0."LastModifiedUser"                      AS "Last Modified By",
#   CAST(NULL AS VARCHAR(255))                   AS "Description",
#   isl0."LastModifiedDateTime"                  AS "Last Modified Date",

#   ad."ad_addr"                                AS "Customer No",
#   ad."ad_line1"                               AS "Address",
#   ad."ad_line2"                               AS "Address 2",
#   ad."ad_line3"                               AS "Address 3",
#   ad."ad_zip"                                 AS "Postal Code",
#   ad."ad_city"                                AS "City",
#   ad."ad_county"                              AS "County",
#   co_ship."CountyDescription"                 AS "County Description",
#   ad."ad_state"                               AS "State",
#   st_ship."StateDescription"                  AS "State Description",
#   ad."ad_country"                             AS "Country",
#   cn_ship."CountryDescription"                AS "Country Description",
#   isl0."SalesRegion"                           AS "Region",

#   isl0."BillToName"                            AS "Bill-To Name",
#   isl0."BillToAddress1"                        AS "Address",
#   isl0."BillToAddress2"                        AS "Address 2",
#   isl0."BillToAddress3"                        AS "Address 3",
#   isl0."BillToZip"                             AS "Postal Code",
#   isl0."BillToCity"                            AS "City",
#   isl0."BillToCountyCode"                      AS "County",
#   co_bill."CountyDescription"                 AS "County Description",
#   isl0."BillToStateCode"                       AS "State",
#   st_bill."StateDescription"                  AS "State Description",
#   isl0."BillToCountryCode"                     AS "Country",
#   cn_bill."CountryDescription"                AS "Country Description",

#   isl0."InvoiceNumber"                         AS "Invoice Number",
#   isl0."InvoiceLine"                           AS "Invoice Line",

#   isl0."SuggestedItem"                         AS "Trace Item",
#   isl0."SuggestedItemDescription"              AS "Trace Item Desc",

#   isl0."CurrencyCode"                          AS "Currency",
#   CAST(NULL AS VARCHAR(40))                   AS "Description",

#   isl0."SellingQuantity"                       AS "Selling Quantity",
#   isl0."SellingUnitofMeasure"                  AS "Selling UM",
#   isl0."UnitPrice"                             AS "Unit Price",
#   isl0."ExtendedPrice"                         AS "Extended Price",

#   isl0."ContractCode"                          AS "Trace Contract",
#   isl0."DistributorContractCode"               AS "Trace Dist Contract",
#   isl0."SuggestedDistUnitPrice"                AS "Trace Dist Unit Price",
#   isl0."SuggestedContractUnitPrice"            AS "Trace Contract Unit Price",
#   isl0."SuggestedContractUOM"                  AS "Trace Contract UM",

#   isl0."DistAssumedChargeback"                 AS "Distributor Chargeback",
#   isl0."PurchasingDays"                        AS "Purchasing Days",

#   isl0."SuggestedContract"                     AS "Contract",
#   CAST(NULL AS VARCHAR(80))                   AS "Description",
#   isl0."SuggestedDistributorContract"          AS "Distributor Contract",
#   CAST(NULL AS VARCHAR(80))                   AS "Description",

#   isl0."EntityCode"                            AS "Entity",
#   isl0."DistributorUnitPrice"                  AS "Distributor Unit Price",
#   isl0."ContractUnitPrice"                     AS "Contract Unit Price",
#   isl0."ContractUnitofMeasure"                 AS "Contract UM",

#   isl0."ChargebackPerUnit"                     AS "Chargeback Per Unit",
#   isl0."ChargebackQuantity"                    AS "Chargeback Quantity",
#   isl0."ExtendedChargeback"                    AS "Extended Chargeback",
#   isl0."Discrepancy"                           AS "Discrepancy",
#   isl0."DisputeQuantity"                       AS "Dispute Quantity",

#   isl0."Remarks"                               AS "External Remarks",
#   CAST(NULL AS VARCHAR(2000))                 AS "Internal Remarks",
#   CAST(NULL AS VARCHAR(255))                  AS "Matching Message",

#   isH."TraceCode"                             AS "Trace Code"

# FROM (
#   SELECT
#     isl."IndirectSalesID",
#     isl."IndAddressID",
#     isl."BuyingGroupID",
#     isl."ItemCode",
#     isl."SalesLine",
#     isl."StatusCode",
#     isl."InvoiceDate",
#     isl."ShipToNumber",
#     isl."ShipToName",
#     isl."SuggestedBuyingGroup",
#     isl."GroupID",
#     isl.HIN1,
#     isl.GLN,
#     isl."DEANumber",
#     isl."IDNGroup",
#     isl."EntityCode",
#     isl."ActionUser",
#     isl."ActionDate",
#     isl."PricingTier",
#     isl."LastModifiedUser",
#     isl."LastModifiedDateTime",
#     isl."SalesRegion",
#     isl."BillToName",
#     isl."BillToAddress1",
#     isl."BillToAddress2",
#     isl."BillToAddress3",
#     isl."BillToZip",
#     isl."BillToCity",
#     isl."BillToCountyCode",
#     isl."BillToStateCode",
#     isl."BillToCountryCode",
#     isl."InvoiceNumber",
#     isl."InvoiceLine",
#     isl."SuggestedItem",
#     isl."SuggestedItemDescription",
#     isl."CurrencyCode",
#     isl."SellingQuantity",
#     isl."SellingUnitofMeasure",
#     isl."UnitPrice",
#     isl."ExtendedPrice",
#     isl."ContractCode",
#     isl."DistributorContractCode",
#     isl."SuggestedDistUnitPrice",
#     isl."SuggestedContractUnitPrice",
#     isl."SuggestedContractUOM",
#     isl."DistAssumedChargeback",
#     isl."PurchasingDays",
#     isl."SuggestedContract",
#     isl."SuggestedDistributorContract",
#     isl."DistributorUnitPrice",
#     isl."ContractUnitPrice",
#     isl."ContractUnitofMeasure",
#     isl."ChargebackPerUnit",
#     isl."ChargebackQuantity",
#     isl."ExtendedChargeback",
#     isl."Discrepancy",
#     isl."DisputeQuantity",
#     isl."Remarks"
#   FROM PUB."IndirectSalesLine" isl
#   WHERE isl."InvoiceDate" >= ?
#   ORDER BY isl."InvoiceDate" DESC
#   LIMIT_CLAUSE
# ) isl0

# JOIN PUB."IndirectSales" isH
#   ON isH."IndirectSalesID" = isl0."IndirectSalesID"

# JOIN PUB."ad_mstr" ad
#   ON ad."ad_domain" = isH."DomainCode"
#  AND ad."ad_addr"   = isH."CustomerCode"

# JOIN PUB."pt_mstr" pt
#   ON pt."pt_domain" = isH."DomainCode"
#  AND pt."pt_part"   = isl0."ItemCode"

# JOIN PUB."IndAddress" ia
#   ON ia."IndAddressID" = isl0."IndAddressID"

# JOIN PUB."BuyingGroup" bg
#   ON bg."BuyingGroupID" = isl0."BuyingGroupID"

# LEFT JOIN (
#   SELECT x."IndAddressID", x."DomainCode", x."BuyingGroupID", x."GroupID", x."StartDate", x."EndDate"
#   FROM PUB."IndAddressGPO" x
#   WHERE COALESCE(x."IsPreferred", 0) = 1
# ) gpo
#   ON gpo."DomainCode"   = ia."DomainCode"
#  AND gpo."IndAddressID" = ia."IndAddressID"
#  AND (gpo."StartDate" IS NULL OR isl0."InvoiceDate" >= gpo."StartDate")
#  AND (gpo."EndDate"   IS NULL OR isl0."InvoiceDate" <= gpo."EndDate")

# LEFT JOIN PUB."State" st_ship
#   ON st_ship."StateCode" = ad."ad_state"
# LEFT JOIN PUB."Country" cn_ship
#   ON cn_ship."CountryCode" = ad."ad_country"
# LEFT JOIN PUB."County" co_ship
#   ON co_ship."CountyCode" = ad."ad_county"

# LEFT JOIN PUB."State" st_bill
#   ON st_bill."StateCode" = isl0."BillToStateCode"
# LEFT JOIN PUB."Country" cn_bill
#   ON cn_bill."CountryCode" = isl0."BillToCountryCode"
# LEFT JOIN PUB."County" co_bill
#   ON co_bill."CountyCode" = isl0."BillToCountyCode"

# ORDER BY isl0."InvoiceDate" DESC


# """
# BASE_SQL = """
# SELECT
#   a."IndAddressCode" AS "Indirect Address",
#   a."AddressName" AS "Indirect Address Name",
#   l."BuyingGroupID" AS "Buying Group",
#   CAST(NULL AS VARCHAR(72)) AS "Description",
#   l."ItemCode" AS "Item",
#   CAST(NULL AS VARCHAR(128)) AS "Description.1",
#   l."SalesLine" AS "Line",
#   CASE
#   WHEN l."StatusCode" IS NULL OR (l."StatusCode") = '' THEN 'Initial'

  
#   WHEN LOWER(l."StatusCode") IN ('1',1) THEN 'Initial'
#   WHEN LOWER(l."StatusCode") IN ('2',2) THEN 'Unmatched'
#   WHEN LOWER(l."StatusCode") IN ('3',3) THEN 'Chargeback-Review'
#   WHEN LOWER(l."StatusCode") IN ('4',4) THEN 'Match-Review'
#   WHEN LOWER(l."StatusCode") IN ('5',5) THEN 'Match-Passed'
#   WHEN LOWER(l."StatusCode") IN ('6',6) THEN 'Approved'


#   ELSE l."StatusCode"
# END AS "Status",
#   l."InvoiceDate" AS "Invoice Date",
#   s."CustomerCode" AS "Customer",
#   l."ShipToNumber" AS "Ship-To Number",
#   CAST(NULL AS VARCHAR(40)) AS "Dist Ship-To Number",
#   l."ShipToName" AS "Ship-To Name",
#   l."SuggestedBuyingGroup" AS "Trace Buying Group",
#   l."GroupID" AS "Group ID",
#   l.HIN1 AS "HIN",
#   l.GLN AS "GLN",
#   l."DEANumber" AS "DEA",
#   l."IDNGroup" AS "IDN",
#   CAST(NULL AS VARCHAR(40)) AS "Distribution Center",
#   l."ActionUser" AS "Action",
#   l."ActionDate" AS "Action Date",
#   CAST(NULL AS VARCHAR(256)) AS "Matching Message",
#   l."PricingTier" AS "Pricing Tier",
#   l."LastModifiedUser" AS "Last Modified By",
#   CAST(NULL AS VARCHAR(72)) AS "Description.2",
#   l."LastModifiedDateTime" AS "Last Modified Date",
#   s."CustomerCode" AS "Customer No",
#   l."ShipToAddress1" AS "Address",
#   l."ShipToAddress2" AS "Address 2",
#   l."ShipToAddress3" AS "Address 3",
#   l."ShipToZip" AS "Postal Code",
#   l."ShipToCity" AS "City",
#   l."ShipToCountyCode" AS "County",
#   co_ship."CountyDescription" AS "County Description",
#   l."ShipToStateCode" AS "State",
#   st_ship."StateDescription" AS "State Description",
#   l."ShipToCountryCode" AS "Country",
#   cn_ship."CountryDescription" AS "Country Description",
#   l."SalesRegion" AS "Region",
#   l."BillToName" AS "Bill-To Name",
#   l."BillToAddress1" AS "Address.1",
#   l."BillToAddress2" AS "Address 2.1",
#   l."BillToAddress3" AS "Address 3.1",
#   l."BillToZip" AS "Postal Code.1",
#   l."BillToCity" AS "City.1",
#   l."BillToCountyCode" AS "County.1",
#   co_bill."CountyDescription" AS "County Description.1",
#   l."BillToStateCode" AS "State.1",
#   st_bill."StateDescription" AS "State Description.1",
#   l."BillToCountryCode" AS "Country.1",
#   cn_bill."CountryDescription" AS "Country Description.1",
#   l."InvoiceNumber" AS "Invoice Number",
#   l."InvoiceLine" AS "Invoice Line",
#   l."SuggestedItem" AS "Trace Item",
#   l."SuggestedItemDescription" AS "Trace Item Desc",
#   l."CurrencyCode" AS "Currency",
#   CAST(NULL AS VARCHAR(32)) AS "Description.3",
#   l."SellingQuantity" AS "Selling Quantity",
#   l."SellingUnitofMeasure" AS "Selling UM",
#   l."UnitPrice" AS "Unit Price",
#   l."ExtendedPrice" AS "Extended Price",
#   l."SuggestedContract" AS "Trace Contract",
#   l."SuggestedDistributorContract" AS "Trace Dist Contract",
#   l."SuggestedDistUnitPrice" AS "Trace Dist Unit Price",
#   l."SuggestedContractUnitPrice" AS "Trace Contract Unit Price",
#   l."SuggestedContractUOM" AS "Trace Contract UM",
#   l."DistAssumedChargeback" AS "Distributor Chargeback",
#   l."PurchasingDays" AS "Purchasing Days",
#   l."ContractCode" AS "Contract",
#   CAST(NULL AS VARCHAR(72)) AS "Description.4",
#   l."DistributorContractCode" AS "Distributor Contract",
#   CAST(NULL AS VARCHAR(72)) AS "Description.5",
#   l."EntityCode" AS "Entity",
#   l."DistributorUnitPrice" AS "Distributor Unit Price",
#   l."ContractUnitPrice" AS "Contract Unit Price",
#   l."ContractUnitofMeasure" AS "Contract UM",
#   l."ChargebackPerUnit" AS "Chargeback Per Unit",
#   l."ChargebackQuantity" AS "Chargeback Quantity",
#   l."ExtendedChargeback" AS "Extended Chargeback",
#   l."Discrepancy" AS "Discrepancy",
#   l."DisputeQuantity" AS "Dispute Quantity",
#   l."CustomNote" AS "External Remarks",
#   l."Remarks" AS "Internal Remarks",
#   CAST(NULL AS VARCHAR(256)) AS "Matching Message.1",
#   s."TraceCode" AS "Trace Code"

# FROM PUB."IndirectSalesLine" l
# JOIN PUB."IndirectSales" s
#   ON s."IndirectSalesID" = l."IndirectSalesID"
# LEFT JOIN PUB."IndAddress" a
#   ON a."IndAddressID" = l."IndAddressID"

# LEFT JOIN PUB."State"   st_ship ON st_ship."StateCode"   = l."ShipToStateCode"
# LEFT JOIN PUB."Country" cn_ship ON cn_ship."CountryCode" = l."ShipToCountryCode"
# LEFT JOIN PUB."County"  co_ship ON co_ship."CountyCode"  = l."ShipToCountyCode"

# LEFT JOIN PUB."State"   st_bill ON st_bill."StateCode"   = l."BillToStateCode"
# LEFT JOIN PUB."Country" cn_bill ON cn_bill."CountryCode" = l."BillToCountryCode"
# LEFT JOIN PUB."County"  co_bill ON co_bill."CountyCode"  = l."BillToCountyCode"

# """


# -------------------------
# 3) Safe WHERE builder
# -------------------------
# def build_where(filters) -> Tuple[str, List]:
#     clauses = List[str]=[]
#     params: List[Any] = []
#     # clauses = []
#     # params: List = []
#     invoiceDateFilterField='isl."InvoiceDate" > ?'
#     invoiceDateFilterValue="2023-12-31"
    
#     clauses.append(invoiceDateFilterField)
#     params.append(invoiceDateFilterValue)

#     for f in filters:
#         field = getattr(f, "field", None) if hasattr(f, "field") else f.get("field")
#         op    = getattr(f, "op", None)    if hasattr(f, "op")    else f.get("op")
#         value = getattr(f, "value", "")   if hasattr(f, "value") else f.get("value", "")

#         if not field or field not in FILTER_FIELDS:
#             continue
#         if value is None:
#             value = ""
#         value = str(value).strip()
#         if value == "":
#             continue

#         col = FILTER_FIELDS[field]

#         if op == "equals":
#             clauses.append(f"{col} = ?")
#             params.append(value)
#         elif op == "not_equals":
#             clauses.append(f"{col} <> ?")
#             params.append(value)
#         elif op == "starts_with":
#             clauses.append(f"{col} LIKE ?")
#             params.append(f"{value}%")
#         elif op == "contains":
#             clauses.append(f"{col} LIKE ?")
#             params.append(f"%{value}%")
#         elif op == "ends_with":
#             clauses.append(f"{col} LIKE ?")
#             params.append(f"%{value}")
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

#     if not clauses:
#         return "", []

#     return " WHERE " + " AND ".join(clauses), params


def build_where(filters) -> Tuple[str, List]:
    clauses: List[str] = []
    params: List[Any] = []

    # Always-on InvoiceDate filter
    clauses.append('isl."TraceDate" > ?')
    params.append("2025-12-31")

    # 1) Normalize + validate incoming filters
    normalized = []
    for f in (filters or []):
        field = getattr(f, "field", None) if hasattr(f, "field") else f.get("field")
        op    = getattr(f, "op", None)    if hasattr(f, "op")    else f.get("op")
        value = getattr(f, "value", "")   if hasattr(f, "value") else f.get("value", "")

        if not field or field not in FILTER_FIELDS:
            continue
        if value is None:
            continue
        value = str(value).strip()
        if value == "":
            continue

        normalized.append((field, op, value))

    if not normalized:
        return " WHERE " + " AND ".join(clauses), params

    # 2) Group POSITIVE ops by (field, op) so we can OR them
    pos_groups: Dict[tuple, List[str]] = defaultdict(list)
    # Keep negative + range as individual AND clauses
    and_terms: List[tuple] = []

    for field, op, value in normalized:
        if op in POSITIVE_OPS:
            pos_groups[(field, op)].append(value)
        elif op in NEGATIVE_OPS or op in RANGE_OPS:
            and_terms.append((field, op, value))
        else:
            # unknown operator -> ignore (or raise)
            continue

    # 3) Build OR groups for positive ops
    for (field, op), values in pos_groups.items():
        col = FILTER_FIELDS[field]

        # Optional: compress equals into IN (...)
        if op == "equals" and len(values) > 1:
            placeholders = ",".join(["?"] * len(values))
            clauses.append(f"({col} IN ({placeholders}))")
            params.extend(values)
            continue

        # Otherwise OR each value
        or_parts = []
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

    # 4) Build AND terms for negative + range ops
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

# -------------------------
# 4) Fetch functions
# -------------------------
def fetch_indirect_sales_lines(limit: int = 10):
# def fetch_indirect_sales_lines():
    # OpenEdge JDBC: FETCH FIRST cannot be parameterized; must be literal
    limit = int(limit)
    if limit < 1:
        limit = 1
    if limit > 5000:
        limit = 5000

    sql = (
        BASE_SQL
        # + '\nORDER BY l."LastModifiedDateTime" DESC\n'
        # + '\nORDER BY l."InvoiceDate" \n'
        + '\nORDER BY isl."InvoiceDate" \n'
        + f"FETCH FIRST {limit} ROWS ONLY"
    )

    with openedge_connection() as conn:
        cur = conn.cursor()
        cur.execute(sql)  # no params here
        columns = [d[0] for d in cur.description]
        # rows = [list(r) for r in cur.fetchall()]
        rows = [list(r) for r in cur.fetchmany(limit)]

    return {"columns": columns, "rows": rows}


def fetch_indirect_sales_lines_search(limit: int, filters):
# def fetch_indirect_sales_lines_search(filters):
    # OpenEdge JDBC: FETCH FIRST cannot be parameterized; must be literal
    # limit = int(limit)
    # if limit < 1:
    #     limit = 1
    # if limit > 5000:
    #     limit = 5000

    where_sql, params = build_where(filters)

    sql = (
        BASE_SQL
        + where_sql
        # + '\nORDER BY l."LastModifiedDateTime" DESC\n'
        # + '\nORDER BY isl."LastModifiedDateTime" DESC\n'
        + f"FETCH FIRST {limit} ROWS ONLY"
    )
    print("SQL:\n", sql)

    with openedge_connection() as conn:
        cur = conn.cursor()
        # WHERE params are still parameterized (safe)
        if params:
            cur.execute(sql, params)
        else:
            cur.execute(sql)

        columns = [d[0] for d in cur.description]
        # rows = [list(r) for r in cur.fetchall()]
        rows = [list(r) for r in cur.fetchmany(limit)]

    return {"columns": columns, "rows": rows}