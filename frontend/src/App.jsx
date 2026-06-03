import React from "react";
import ExcelGrid from "./components/ExcelGrid";
import FilterBar from "./components/FilterBar";
import ExcelJS from "exceljs";
import { saveAs } from "file-saver";
import {
  fetchFilterFields,
  fetchIndirectSalesLines,
  searchIndirectSalesLines,
  exportIndirectSalesLinesCSV
} from "./lib/api";

export default function App() {
  const [fields, setFields] = React.useState([]);
  const [filters, setFilters] = React.useState([]);
  const [limit, setLimit] = React.useState(5000);
  const [isSearchMode, setIsSearchMode] = React.useState(false);
  const [columns, setColumns] = React.useState([]);
  const [rows, setRows] = React.useState([]);
  const [fullData,setFullData]= React.useState([])
  const [loading, setLoading] = React.useState(false);
  const [error, setError] = React.useState(null);
  const [page, setPage] = React.useState(1);
  const [pageSize] = React.useState(500);
  const [pagination, setPagination] = React.useState({
    page: 1,
    page_size: 500,
    total_rows: 0,
    total_pages: 0,
    has_next: false,
    has_prev: false,
  });

  const urnList = [
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.IndAddressCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.IndAddressName",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BuyingGroupCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BuyingGroupDescription",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ItemCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ItemDescription",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SalesLine",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.StatusCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.InvoiceDate",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.InvoiceNumber",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.InvoiceLine",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomerCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomShort3",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToName",
  // "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.GroupID",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.HIN1",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.GLN",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.DEANumber",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.IDNGroup",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomShort0",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.Action",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ActionDate",
  // "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.LineErrorMessage",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.PricingTier",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomShort2",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToAddress1",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToAddress2",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToAddress3",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToZip",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToCity",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ShipToStateCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToName",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToAddress1",
  // "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToAddress2",
  // "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToAddress3",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToZip",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToCity",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.BillToStateCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedItem",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedItemDescription",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CurrencyCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SellingQuantity",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SellingUnitOfMeasure",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.UnitPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ExtendedPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedContract",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedDistUnitPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedContractUnitPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.SuggestedContractUOM",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.DistAssumedChargeback",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.PurchasingDays",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ContractCode",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ContractDescription",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.DistributorUnitPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ContractUnitPrice",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ContractUnitOfMeasure",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ChargebackPerUnit",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ChargebackQuantity",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.ExtendedChargeback",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.Discrepancy",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.DisputeQuantity",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.Remarks",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomLong0",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.CustomNote",
  "urn:field:com.qad.tam.indirectsales.IIndirectSalesLineV2:IndirectSalesLineV2.TraceCode"
  

  // ... continue in exact column order
];

  // async function loadPage(pageToLoad = 1) {
  //   try {
  //     setError("");
  //     const data = await fetchIndirectSalesLines(pageToLoad, pageSize);
  //     console.log(data);

  //     setColumns(data?.columns || []);
  //     setRows(data?.rows || []);
  //     setPagination(
  //       data?.pagination || {
  //         page: 1,
  //         page_size: 200,
  //         total_rows: 0,
  //         total_pages: 0,
  //         has_next: false,
  //         has_prev: false,
  //       }
  //     );
  //     setPage(pageToLoad);
  //   } catch (e) {
  //     setError(e?.message || String(e));
  //   }
  // }

  async function loadPage(pageToLoad = 1) {
  try {
    setLoading(true); // ✅ start loader
    setError("");

    const data = await fetchIndirectSalesLines(pageToLoad, pageSize);
    console.log(data)
    setFullData(data)
    setColumns(data?.columns || []);
    setRows(data?.rows || []);
    setPagination(
      data?.pagination || {
        page: 1,
        page_size: 500,
        total_rows: 0,
        total_pages: 0,
        has_next: false,
        has_prev: false,
      }
    );
    setPage(pageToLoad);
  } catch (e) {
    setError(e?.message || String(e));
  } finally {
    setLoading(false); // ✅ stop loader
  }
}

async function loadSearchPage(pageToLoad = 1) {
    try {
      setLoading(true);
      setError("");

      const data = await searchIndirectSalesLines({
        page: pageToLoad,
        page_size: pageSize,
        filters,
      });

      console.log(data)

      setColumns(data?.columns || []);
      setRows(data?.rows || []);
      setPagination(
        data?.pagination || {
          page: 1,
          page_size: 500,
          total_rows: 0,
          total_pages: 0,
          has_next: false,
          has_prev: false,
        }
      );
      setPage(pageToLoad);
    } catch (e) {
      setError(e?.message || String(e));
    } finally {
      setLoading(false);
    }
  }

  async function init() {
    try {
      const f = await fetchFilterFields();
      setFields(f.fields || []);
      // default 1 row like AUX
      if ((f.fields || []).length > 0) {
        setFilters([{ field: f.fields[0], op: "starts_with", value: "" }]);
      }
      // initial data
      // const data = await fetchIndirectSalesLines(50);
      // await loadPage(1);
      // const data = await fetchIndirectSalesLines();
      // console.log(data)
      // setColumns(data?.columns || []);
      // setRows(data?.rows || []);
    } catch (e) {
      setError(e?.message || String(e));
    }
  }

  async function onSearch() {
    setLoading(true);
    setError(null);

    try {
      setIsSearchMode(true);

      // const data = await searchIndirectSalesLines({
      //   page: 1,
      //   page_size: pageSize,
      //   filters,
      // });

      // setColumns(data?.columns || []);
      // setRows(data?.rows || []);
      // setPagination(
      //   data?.pagination || {
      //     page: 1,
      //     page_size: pageSize,
      //     total_rows: 0,
      //     total_pages: 0,
      //     has_next: false,
      //     has_prev: false,
      //   }
      // );
      // setPage(1);
      await loadSearchPage(1)

    } catch (e) {
      setError(e?.message || String(e));
    } finally {
      setLoading(false);
      // setIsSearchMode(false);
    }
  }

  // const handleNext = async () => {
  //   if (!pagination.has_next) return;
  //   await loadPage(page + 1);
  // };

  // const handlePrev = async () => {
  //   if (!pagination.has_prev) return;
  //   await loadPage(page - 1);
  // };

  const handleNext = async () => {
  if (!pagination.has_next) return;
  if (isSearchMode) {
    await loadSearchPage(page + 1);
  } else {
    await loadPage(page + 1);
  }
};

const handlePrev = async () => {
  if (!pagination.has_prev) return;
  if (isSearchMode) {
    await loadSearchPage(page - 1);
  } else {
    await loadPage(page - 1);
  }
};

  React.useEffect(() => {
    init();
  }, []);

  function downloadCSV() {
  if (!columns.length || !rows.length) return;

  // Extract column headers (adjust if your column structure differs)
  const headers = columns.map(col => col.header || col.accessor || col);

  const csvRows = [];

  // Header row
  // csvRows.push(headers.join(","));
  csvRows.push(headers.map(h => `"${String(h).replace(/"/g, '""')}"`).join(","));

  // Data rows
  // rows.forEach(row => {
  //   const values = headers.map(header => {
  //     let val = row[header] ?? "";

  //     // Escape quotes
  //     val = String(val).replace(/"/g, '""');

  //     // Wrap in quotes to handle commas
  //     return `"${val}"`;
  //   });

  //   csvRows.push(values.join(","));
  // });

  

const staticRow = headers.map((_, i) => {
  const val = urnList[i] || "";
  return `"${String(val).replace(/"/g, '""')}"`;
});

csvRows.push(staticRow.join(","));

//  const allowedValuesRow = headers.map(header => {
//     if (header === "Action") {
//       return `"Approve|Reject|Reverse|None"`;
//     }
//     return `""`;
//   });

//   csvRows.push(allowedValuesRow.join(","));

  rows.forEach(row => {
    const values = row.map(val => {
      val = val ?? "";
      val = String(val).replace(/"/g, '""');
      return `"${val}"`;
    });

    csvRows.push(values.join(","));
  });

  const csvContent = csvRows.join("\n");

  // Create downloadable blob
  const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);

  const link = document.createElement("a");
  link.href = url;
  link.setAttribute("download", "indirect_sales.csv");
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

// async function downloadAllCSV() {
//   try {
//     setLoading(true);
//     setError(null);

//     const blob = await exportIndirectSalesLinesCSV({ filters });

//     const url = URL.createObjectURL(blob);
//     const link = document.createElement("a");
//     link.href = url;
//     link.setAttribute("download", "indirect_sales_full.csv");
//     document.body.appendChild(link);
//     link.click();
//     document.body.removeChild(link);
//     URL.revokeObjectURL(url);
//   } catch (e) {
//     setError(e?.message || String(e));
//   } finally {
//     setLoading(false);
//   }
// }

// async function downloadAllCSV() {
//   try {
//     setLoading(true);
//     setError(null);

//     // Fetch CSV blob
//     const blob = await exportIndirectSalesLinesCSV({ filters });

//     // Convert blob -> text
//     const csvText = await blob.text();

//     // Convert CSV text -> array of arrays
//     const rows = csvText
//       .split("\n")
//       .map(row => row.split(","));

//     // Insert urnList as 2nd row
//     rows.splice(1, 0, urnList);

//     // Create NEW workbook
//     const workbook = XLSX.utils.book_new();

//     // Create worksheet
//     const worksheet = XLSX.utils.aoa_to_sheet(rows);

//     // Append worksheet
//     XLSX.utils.book_append_sheet(
//       workbook,
//       worksheet,
//       "IndirectSales"
//     );

//     // FORCE xlsx output
//     XLSX.writeFile(workbook, "indirect_sales_full.xlsx", {
//       bookType: "xlsx",
//     });

//   } catch (e) {
//     setError(e?.message || String(e));
//   } finally {
//     setLoading(false);
//   }
// }

async function downloadAllCSV() {
  try {
    setLoading(true);
    setError(null);

    const blob = await exportIndirectSalesLinesCSV({ filters });
    const csvText = await blob.text();

    const rows = csvText
      .trim()
      .split(/\r?\n/)
      .map((row) =>
        row
          .split(",")
          .map((cell) =>
            String(cell)
              .replace(/^"|"$/g, "")
              .replace(/""/g, '"')
          )
      );

    const headers = rows[0] || [];
    const dataRows = rows.slice(1);

    const workbook = new ExcelJS.Workbook();
    const worksheet = workbook.addWorksheet("IndirectSales");

    worksheet.addRow(headers);
    worksheet.addRow(urnList);

    dataRows.forEach((row) => {
      worksheet.addRow(row);
    });

     // ----------------------------
    // Column indexes
    // ----------------------------
    const invoiceDateColIndex =
      headers.findIndex(
        (h) => String(h).replace(/"/g, "").trim() === "Invoice Date"
      ) + 1;

    const actionColIndex =
      headers.findIndex(
        (h) => String(h).replace(/"/g, "").trim() === "Action"
      ) + 1;

    // ----------------------------
    // Date formatting helper
    // ----------------------------
    function formatToMDY(value) {
      if (!value) return "";

      const date = new Date(value);

      if (isNaN(date.getTime())) return "";

      const month = date.getMonth() + 1;
      const day = date.getDate();
      const year = date.getFullYear();

      return `${month}/${day}/${year}`; // M/d/yyyy
    }

    // ----------------------------
    // Apply Invoice Date formatting
    // ----------------------------
    if (invoiceDateColIndex > 0) {
      for (let rowNumber = 3; rowNumber <= worksheet.rowCount; rowNumber++) {
        const cell = worksheet.getCell(rowNumber, invoiceDateColIndex);
        cell.value = formatToMDY(cell.value);
      }
    }

    if (actionColIndex > 0) {
      for (let rowNumber = 3; rowNumber <= worksheet.rowCount; rowNumber++) {
        worksheet.getCell(rowNumber, actionColIndex).dataValidation = {
          type: "list",
          allowBlank: true,
          formulae: ['"Approve,Approve Dist CB,Reject,Reverse,None"'],
          showErrorMessage: true,
          errorStyle: "error",
          errorTitle: "Invalid Action",
          error: "Please select Approve,Approve Dist CB, Reject, Reverse, or None.",
        };
      }
    }

    worksheet.columns.forEach((column) => {
      column.width = 22;
    });

    const buffer = await workbook.xlsx.writeBuffer();

    saveAs(
      new Blob([buffer], {
        type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      }),
      "indirect_sales_full.xlsx"
    );
  } catch (e) {
    setError(e?.message || String(e));
  } finally {
    setLoading(false);
  }
}


// async function downloadAllCSV() {
//   try {
//     setLoading(true);
//     setError(null);

//     // Fetch CSV blob from backend
//     const blob = await exportIndirectSalesLinesCSV({ filters });

//     // Convert blob -> text
//     const csvText = await blob.text();

//     // Parse CSV into workbook
//     const workbook = XLSX.read(csvText, {
//       type: "string",
//       raw: true,
//     });

//     // Get first sheet
//     const sheetName = workbook.SheetNames[0];
//     const worksheet = workbook.Sheets[sheetName];

//     // Convert sheet to array-of-arrays
//     const data = XLSX.utils.sheet_to_json(worksheet, {
//       header: 1,
//       raw: true,
//     });

//     // Insert URN row as 2nd row
//     // Row 1 = headers
//     // Row 2 = urnList
//     data.splice(1, 0, urnList);

//     // Rebuild worksheet
//     const newWorksheet = XLSX.utils.aoa_to_sheet(data);

//     // Replace worksheet
//     workbook.Sheets[sheetName] = newWorksheet;

//     // Download XLSX
//     XLSX.writeFile(workbook, "indirect_sales_full.xlsx");

//   } catch (e) {
//     setError(e?.message || String(e));
//   } finally {
//     setLoading(false);
//   }
// }



// working version

// async function downloadAllCSV() {
//   try {
//     setLoading(true);
//     setError(null);

//     const exportPageSize = 500;

//     let currentPage = 1;
//     let totalPages = 1;
//     let allRows = [];
//     let allColumns = [];

//     while (currentPage <= totalPages) {
//       const data = await searchIndirectSalesLines({
//         page: currentPage,
//         page_size: exportPageSize,
//         filters,
//       });

//       if (currentPage === 1) {
//         allColumns = data?.columns || [];
//         totalPages = data?.pagination?.total_pages || 1;
//       }

//       const pageRows = data?.rows || [];
//       allRows.push(...pageRows);

//       currentPage += 1;
//     }

//     const headers = allColumns.map((col) => col.header || col.accessor || col);
//     const csvRows = [];

//     csvRows.push(
//       headers.map((h) => `"${String(h).replace(/"/g, '""')}"`).join(",")
//     );

//     allRows.forEach((row) => {
//       const values = row.map((val) => {
//         val = val ?? "";
//         val = String(val).replace(/"/g, '""');
//         return `"${val}"`;
//       });

//       csvRows.push(values.join(","));
//     });

//     const blob = new Blob([csvRows.join("\n")], {
//       type: "text/csv;charset=utf-8;",
//     });

//     const url = URL.createObjectURL(blob);
//     const link = document.createElement("a");

//     link.href = url;
//     link.setAttribute("download", "indirect_sales_full.csv");
//     document.body.appendChild(link);
//     link.click();
//     document.body.removeChild(link);
//     URL.revokeObjectURL(url);
//   } catch (e) {
//     setError(e?.message || String(e));
//   } finally {
//     setLoading(false);
//   }
// }

// async function downloadAllCSV() {
//     try {
//       setLoading(true);

//       const data = await searchIndirectSalesLines({
//         page: 1,
//         page_size: 500,
//         filters,
//       });

//       const allRows = data?.rows || [];
//       const allColumns = data?.columns || [];

//       const headers = allColumns.map((col) => col.header || col.accessor || col);
//       const csvRows = [];

//       csvRows.push(
//         headers.map((h) => `"${String(h).replace(/"/g, '""')}"`).join(",")
//       );

//       allRows.forEach((row) => {
//         const values = row.map((val) => {
//           val = val ?? "";
//           val = String(val).replace(/"/g, '""');
//           return `"${val}"`;
//         });

//         csvRows.push(values.join(","));
//       });

//       const blob = new Blob([csvRows.join("\n")], {
//         type: "text/csv;charset=utf-8;",
//       });

//       const url = URL.createObjectURL(blob);
//       const link = document.createElement("a");

//       link.href = url;
//       link.setAttribute("download", "indirect_sales_full.csv");
//       document.body.appendChild(link);
//       link.click();
//       document.body.removeChild(link);
//       URL.revokeObjectURL(url);
//     } catch (e) {
//       setError(e?.message || String(e));
//     } finally {
//       setLoading(false);
//     }
//   }

  // async function onSearch() {
  //   setLoading(true);
  //   setError(null);
  //   try {
  //     const data = await searchIndirectSalesLines({ limit, filters });
  //     setColumns(data?.columns || []);
  //     setRows(data?.rows || []);
  //   } catch (e) {
  //     setError(e?.message || String(e));
  //   } finally {
  //     setLoading(false);
  //   }
  // }

  


//   async function onSearch() {
//   setLoading(true);
//   setError(null);
//   setIsSearchMode(true)

//   try {
//     const data = await searchIndirectSalesLines({
//       page: 1,
//       page_size: pageSize,
//       filters,
//     });

//     setColumns(data?.columns || []);
//     setRows(data?.rows || []);
//     setPagination(
//       data?.pagination || {
//         page: 1,
//         page_size: pageSize,
//         total_rows: 0,
//         total_pages: 0,
//         has_next: false,
//         has_prev: false,
//       }
//     );
//     setPage(1);
//   } catch (e) {
//     setError(e?.message || String(e));
//   } finally {
//     setLoading(false);
//   }
// }


//   // function onClear() {
//   //   setFilters([]);
//   //   setError(null);
//   // }

//   function onClear() {
//   setFilters([]);
//   setError(null);
//   setIsSearchMode(false);
//   loadPage(1);
// }





  function onClear() {
    setFilters([]);
    setError(null);
    setIsSearchMode(false);
    loadPage(1);
  }

  return (
    <div style={{ padding: 12, background: "#f3f4f6", minHeight: "100vh" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 10 }}>
        <h2 style={{ margin: 0, fontSize: 18 }}>Indirect Sales (AUX Browse)</h2>
      </div>

      <FilterBar
        fields={fields}
        filters={filters}
        setFilters={setFilters}
        onSearch={onSearch}
        onClear={onClear}
        limit={limit}
        setLimit={setLimit}
        loading={loading}
      />

      {error ? (
        <div
          style={{
            marginTop: 10,
            padding: 12,
            background: "#fff",
            border: "1px solid #ef4444",
            borderRadius: 10,
            color: "#b91c1c",
          }}
        >
          <b>Error:</b> {error}
        </div>
      ) : null}

      <div style={{ marginBottom: 12 }}>
        <strong>Page:</strong> {pagination.page} / {pagination.total_pages}{" "}
        &nbsp; | &nbsp;
        <strong>Total Rows:</strong> {pagination.total_rows} &nbsp; | &nbsp;
        <strong>Page Size:</strong> {pagination.page_size}
        &nbsp; | &nbsp;
        <strong>Mode:</strong> {isSearchMode ? "Filtered Search" : "Default Browse"}
      </div>

      <div style={{ marginBottom: 12 }}>
        <button onClick={handlePrev} disabled={!pagination.has_prev}>
          Previous
        </button>
        <button onClick={handleNext} disabled={!pagination.has_next} style={{ marginLeft: 8 }}>
          Next
        </button>
        {/* <button
    onClick={downloadCSV}
    disabled={!rows.length}
    style={{ marginLeft: 16 }}
  >
    Download current Page to CSV
  </button> */}
        <button
    onClick={downloadAllCSV}
    disabled={!rows.length || loading}
    style={{ marginLeft: 16 }}
  >
    Download Full Data CSV
  </button>
      </div>

      {/*<div style={{ marginTop: 10 }}>
        {columns.length > 0 ? (
          <ExcelGrid columns={columns} rows={rows} />
        ) : (
          <div style={{ padding: 12, background: "#fff", border: "1px solid #e5e7eb", borderRadius: 10 }}>
            No data loaded yet.
          </div>
        )}
      </div>*/}
      <div style={{ position: "relative" }}>
  {loading && (
    <div
      style={{
        position: "absolute",
        inset: 0,
        background: "rgba(255,255,255,0.6)",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        zIndex: 10,
        borderRadius: 10,
      }}
    >
      <div style={{ fontSize: 16, fontWeight: 500 }}>
        Loading...
      </div>
    </div>
  )}

  {columns.length > 0 ? (
    <ExcelGrid columns={columns} rows={rows} />
  ) : (
    <div style={{ padding: 12, background: "#fff", border: "1px solid #e5e7eb", borderRadius: 10 }}>
      No data loaded yet.
    </div>
  )}
</div>
    </div>
  );
}
