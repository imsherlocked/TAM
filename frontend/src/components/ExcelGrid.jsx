// // src/components/ExcelGrid.jsx
// import React from "react";
// import { useVirtualizer } from "@tanstack/react-virtual";

// /**
//  * Excel-like grid that:
//  * - Preserves exact Excel column order (supports duplicate header names)
//  * - Uses CSS Grid with fixed column widths so header + rows align perfectly
//  * - Right-aligns numeric columns with tabular numbers (Excel-style)
//  * - Virtualizes rows for performance
//  */

// function safeCell(value) {
//   if (value === null || value === undefined) return "";
//   // stringify objects (rare, but keeps UI from exploding)
//   if (typeof value === "object") return JSON.stringify(value);
//   return String(value);
// }

// // Heuristic: treat these headers as numeric columns
// function isNumericColumn(header) {
//   const h = String(header || "").toLowerCase();
//   return (
//     h.includes("quantity") ||
//     h.includes("qty") ||
//     h.includes("price") ||
//     h.includes("amount") ||
//     h.includes("extended") ||
//     h.includes("charge") ||
//     h.includes("discrepancy") ||
//     h.includes("tier") ||
//     h.includes("days") ||
//     h.includes("line") ||
//     h.includes("number")
//   );
// }

// export default function ExcelGrid({ columns, rows }) {
//   // Build column meta (unique id per index to support duplicate header names)
//   const colMeta = React.useMemo(() => {
//     return (columns || []).map((header, idx) => {
//       const numeric = isNumericColumn(header);
//       return {
//         id: `col_${idx}`,
//         header: String(header ?? ""),
//         index: idx,
//         numeric,
//         // fixed widths: tweak as needed
//         width: numeric ? 150 : 220,
//       };
//     });
//   }, [columns]);

//   // grid template (same for header + every row => perfect alignment)
//   const gridTemplateColumns = React.useMemo(() => {
//     return colMeta.map((c) => `${c.width}px`).join(" ");
//   }, [colMeta]);

//   // Virtualize rows (body only)
//   const parentRef = React.useRef(null);

//   const rowVirtualizer = useVirtualizer({
//     count: rows?.length ?? 0,
//     getScrollElement: () => parentRef.current,
//     estimateSize: () => 34,
//     overscan: 12,
//   });

//   const virtualItems = rowVirtualizer.getVirtualItems();
//   const totalSize = rowVirtualizer.getTotalSize();

//   return (
//     <div className="gridRoot">
//       <div className="toolbar">
//         <div className="meta">
//           <span>
//             <b>Rows:</b> {rows?.length ?? 0}
//           </span>
//           <span>
//             <b>Columns:</b> {columns?.length ?? 0}
//           </span>
//         </div>
//         <div className="hint">Scroll horizontally like Excel</div>
//       </div>

//       <div className="tableWrap" ref={parentRef}>
//         {/* Sticky Header */}
//         <div
//           className="headerRow"
//           style={{
//             gridTemplateColumns,
//           }}
//         >
//           {colMeta.map((col) => (
//             <div
//               key={col.id}
//               className={`cell headerCell ${col.numeric ? "num" : ""}`}
//               title={col.header}
//             >
//               {col.header}
//             </div>
//           ))}
//         </div>

//         {/* Virtualized Body */}
//         <div style={{ height: totalSize, position: "relative" }}>
//           {virtualItems.map((vRow) => {
//             const row = rows[vRow.index] || [];
//             return (
//               <div
//                 key={vRow.key}
//                 className={`dataRow ${vRow.index % 2 === 0 ? "even" : "odd"}`}
//                 style={{
//                   gridTemplateColumns,
//                   position: "absolute",
//                   top: 0,
//                   left: 0,
//                   transform: `translateY(${vRow.start}px)`,
//                 }}
//               >
//                 {colMeta.map((col) => (
//                   <div
//                     key={col.id}
//                     className={`cell dataCell ${col.numeric ? "num" : ""}`}
//                     title={safeCell(row[col.index])}
//                   >
//                     {safeCell(row[col.index])}
//                   </div>
//                 ))}
//               </div>
//             );
//           })}
//         </div>
//       </div>

//       <style>{css}</style>
//     </div>
//   );
// }

// const css = `
// .gridRoot {
//   display: flex;
//   flex-direction: column;
//   gap: 10px;
//   height: calc(100vh - 24px);
// }

// .toolbar {
//   display: flex;
//   align-items: center;
//   justify-content: space-between;
//   gap: 12px;
//   padding: 10px 12px;
//   border: 1px solid #e5e7eb;
//   border-radius: 10px;
//   background: #fff;
// }

// .meta {
//   display: flex;
//   gap: 12px;
//   color: #111827;
//   font-size: 14px;
// }

// .hint {
//   color: #6b7280;
//   font-size: 13px;
// }

// .tableWrap {
//   flex: 1;
//   overflow: auto;
//   border: 1px solid #e5e7eb;
//   border-radius: 10px;
//   background: white;
//   position: relative;
// }

// /* IMPORTANT: header + row both use CSS Grid with the same template */
// .headerRow {
//   position: sticky;
//   top: 0;
//   z-index: 2;
//   display: grid;
//   width: max-content;
//   background: #f9fafb;
//   border-bottom: 1px solid #e5e7eb;
// }

// /* each row is also a grid with same columns */
// .dataRow {
//   display: grid;
//   width: max-content;
// }

// .cell {
//   padding: 8px 10px;
//   border-right: 1px solid #eef2f7;
//   white-space: nowrap;
//   overflow: hidden;
//   text-overflow: ellipsis;
//   font-size: 13px;
//   color: #111827;
// }

// .headerCell {
//   font-weight: 600;
//   user-select: none;
//   background: #f9fafb;
// }

// .dataCell {
//   background: transparent;
// }

// .dataRow.even {
//   background: #ffffff;
// }

// .dataRow.odd  {
//   background: #fcfcfd;
// }

// /* Excel-like numeric alignment */
// .num {
//   text-align: right;
//   font-variant-numeric: tabular-nums;
//   font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
// }
// `;


// src/components/ExcelGrid.jsx
import React from "react";
import { useVirtualizer } from "@tanstack/react-virtual";

const STORAGE_KEY = "indirectSalesGridPreferences";

function safeCell(value) {
  if (value === null || value === undefined) return "";
  if (typeof value === "object") return JSON.stringify(value);
  return String(value);
}

function isNumericColumn(header) {
  const h = String(header || "").toLowerCase();
  return (
    h.includes("quantity") ||
    h.includes("qty") ||
    h.includes("price") ||
    h.includes("amount") ||
    h.includes("extended") ||
    h.includes("charge") ||
    h.includes("discrepancy") ||
    h.includes("tier") ||
    h.includes("days") ||
    h.includes("line") ||
    h.includes("number")
  );
}

function getDefaultWidth(header) {
  return isNumericColumn(header) ? 150 : 220;
}

export default function ExcelGrid({ columns, rows }) {
  const parentRef = React.useRef(null);
  const resizingRef = React.useRef(null);

  const [columnSettings, setColumnSettings] = React.useState({});
  const [showColumnPanel, setShowColumnPanel] = React.useState(false);
  const [columnSearch, setColumnSearch] = React.useState("");

  React.useEffect(() => {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) setColumnSettings(JSON.parse(saved));
    } catch {
      setColumnSettings({});
    }
  }, []);

  React.useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(columnSettings));
    } catch {
      // ignore localStorage failures
    }
  }, [columnSettings]);

  const allColumns = React.useMemo(() => {
    return (columns || []).map((header, idx) => {
      const key = `${idx}_${String(header ?? "")}`;
      const saved = columnSettings[key] || {};

      return {
        key,
        id: `col_${idx}`,
        header: String(header ?? ""),
        index: idx,
        numeric: isNumericColumn(header),
        width: saved.width || getDefaultWidth(header),
        hidden: saved.hidden || false,
      };
    });
  }, [columns, columnSettings]);

  const visibleColumns = React.useMemo(() => {
    return allColumns.filter((col) => !col.hidden);
  }, [allColumns]);

  const gridTemplateColumns = React.useMemo(() => {
    return visibleColumns.map((c) => `${c.width}px`).join(" ");
  }, [visibleColumns]);

  const rowVirtualizer = useVirtualizer({
    count: rows?.length ?? 0,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 34,
    overscan: 12,
  });

  function updateColumnSetting(colKey, patch) {
    setColumnSettings((prev) => ({
      ...prev,
      [colKey]: {
        ...(prev[colKey] || {}),
        ...patch,
      },
    }));
  }

  function startResize(e, col) {
    e.preventDefault();

    resizingRef.current = {
      colKey: col.key,
      startX: e.clientX,
      startWidth: col.width,
    };

    document.addEventListener("mousemove", handleResize);
    document.addEventListener("mouseup", stopResize);
  }

  function handleResize(e) {
    const resizing = resizingRef.current;
    if (!resizing) return;

    const diff = e.clientX - resizing.startX;
    const nextWidth = Math.max(80, resizing.startWidth + diff);

    updateColumnSetting(resizing.colKey, { width: nextWidth });
  }

  function stopResize() {
    resizingRef.current = null;
    document.removeEventListener("mousemove", handleResize);
    document.removeEventListener("mouseup", stopResize);
  }

  function toggleColumn(col) {
    updateColumnSetting(col.key, { hidden: !col.hidden });
  }

  function showAllColumns() {
    const next = {};

    allColumns.forEach((col) => {
      next[col.key] = {
        ...(columnSettings[col.key] || {}),
        hidden: false,
      };
    });

    setColumnSettings(next);
  }

  function resetLayout() {
    setColumnSettings({});
    localStorage.removeItem(STORAGE_KEY);
  }

  const filteredPanelColumns = React.useMemo(() => {
    const q = columnSearch.trim().toLowerCase();
    if (!q) return allColumns;

    return allColumns.filter((col) =>
      col.header.toLowerCase().includes(q)
    );
  }, [allColumns, columnSearch]);

  const virtualItems = rowVirtualizer.getVirtualItems();
  const totalSize = rowVirtualizer.getTotalSize();

  return (
    <div className="gridRoot">
      <div className="toolbar">
        <div className="meta">
          <span><b>Rows:</b> {rows?.length ?? 0}</span>
          <span><b>Visible Columns:</b> {visibleColumns.length}</span>
          <span><b>Total Columns:</b> {columns?.length ?? 0}</span>
        </div>

        <div className="toolbarActions">
          <button className="toolbarBtn" onClick={() => setShowColumnPanel(true)}>
            Columns
          </button>
          <button className="toolbarBtn" onClick={showAllColumns}>
            Show All
          </button>
          <button className="toolbarBtn danger" onClick={resetLayout}>
            Reset Layout
          </button>
        </div>
      </div>

      {showColumnPanel && (
        <div className="panelBackdrop" onClick={() => setShowColumnPanel(false)}>
          <div className="columnPanel" onClick={(e) => e.stopPropagation()}>
            <div className="panelHeader">
              <div>
                <div className="panelTitle">Column Visibility</div>
                <div className="panelSub">
                  Hide columns only in the UI. Export remains unchanged.
                </div>
              </div>
              <button className="closeBtn" onClick={() => setShowColumnPanel(false)}>
                ✕
              </button>
            </div>

            <input
              className="columnSearch"
              value={columnSearch}
              onChange={(e) => setColumnSearch(e.target.value)}
              placeholder="Search columns..."
            />

            <div className="columnList">
              {filteredPanelColumns.map((col) => (
                <label className="columnOption" key={col.key}>
                  <input
                    type="checkbox"
                    checked={!col.hidden}
                    onChange={() => toggleColumn(col)}
                  />
                  <span title={col.header}>{col.header}</span>
                </label>
              ))}
            </div>

            <div className="panelFooter">
              <button className="toolbarBtn" onClick={showAllColumns}>
                Show All
              </button>
              <button className="toolbarBtn danger" onClick={resetLayout}>
                Reset
              </button>
              <button className="toolbarBtn primary" onClick={() => setShowColumnPanel(false)}>
                Done
              </button>
            </div>
          </div>
        </div>
      )}

      <div className="tableWrap" ref={parentRef}>
        <div className="headerRow" style={{ gridTemplateColumns }}>
          {visibleColumns.map((col) => (
            <div
              key={col.id}
              className={`cell headerCell ${col.numeric ? "num" : ""}`}
              title={col.header}
            >
              <span className="headerText">{col.header}</span>

              <button
                className="hideColumnBtn"
                onClick={() => toggleColumn(col)}
                title="Hide column"
              >
                ×
              </button>

              <span
                className="resizeHandle"
                onMouseDown={(e) => startResize(e, col)}
                title="Drag to resize"
              />
            </div>
          ))}
        </div>

        <div style={{ height: totalSize, position: "relative" }}>
          {virtualItems.map((vRow) => {
            const row = rows[vRow.index] || [];

            return (
              <div
                key={vRow.key}
                className={`dataRow ${vRow.index % 2 === 0 ? "even" : "odd"}`}
                style={{
                  gridTemplateColumns,
                  position: "absolute",
                  top: 0,
                  left: 0,
                  transform: `translateY(${vRow.start}px)`,
                }}
              >
                {visibleColumns.map((col) => (
                  <div
                    key={col.id}
                    className={`cell dataCell ${col.numeric ? "num" : ""}`}
                    title={safeCell(row[col.index])}
                  >
                    {safeCell(row[col.index])}
                  </div>
                ))}
              </div>
            );
          })}
        </div>
      </div>

      <style>{css}</style>
    </div>
  );
}

const css = `
.gridRoot {
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: calc(100vh - 24px);
}

.toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 10px 12px;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  background: #fff;
}

.meta {
  display: flex;
  gap: 12px;
  color: #111827;
  font-size: 14px;
  flex-wrap: wrap;
}

.toolbarActions {
  display: flex;
  gap: 8px;
  align-items: center;
}

.toolbarBtn {
  border: 1px solid #d1d5db;
  background: #fff;
  color: #111827;
  border-radius: 8px;
  padding: 7px 11px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 600;
}

.toolbarBtn:hover {
  background: #f9fafb;
}

.toolbarBtn.primary {
  background: #2563eb;
  color: #fff;
  border-color: #2563eb;
}

.toolbarBtn.danger {
  color: #b91c1c;
}

.tableWrap {
  flex: 1;
  overflow: auto;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  background: white;
  position: relative;
}

.headerRow {
  position: sticky;
  top: 0;
  z-index: 2;
  display: grid;
  width: max-content;
  background: #f9fafb;
  border-bottom: 1px solid #e5e7eb;
}

.dataRow {
  display: grid;
  width: max-content;
}

.cell {
  padding: 8px 10px;
  border-right: 1px solid #eef2f7;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  font-size: 13px;
  color: #111827;
  min-height: 34px;
  box-sizing: border-box;
}

.headerCell {
  font-weight: 600;
  user-select: none;
  background: #f9fafb;
  position: relative;
  padding-right: 34px;
}

.headerText {
  display: block;
  overflow: hidden;
  text-overflow: ellipsis;
}

.hideColumnBtn {
  position: absolute;
  right: 14px;
  top: 7px;
  width: 18px;
  height: 18px;
  border: none;
  background: transparent;
  color: #9ca3af;
  cursor: pointer;
  font-size: 14px;
  line-height: 18px;
}

.hideColumnBtn:hover {
  color: #dc2626;
}

.resizeHandle {
  position: absolute;
  top: 0;
  right: 0;
  width: 7px;
  height: 100%;
  cursor: col-resize;
  border-right: 2px solid transparent;
}

.resizeHandle:hover {
  border-right-color: #2563eb;
}

.dataRow.even {
  background: #ffffff;
}

.dataRow.odd {
  background: #fcfcfd;
}

.num {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

.panelBackdrop {
  position: fixed;
  inset: 0;
  background: rgba(17, 24, 39, 0.35);
  z-index: 50;
  display: flex;
  justify-content: flex-end;
}

.columnPanel {
  width: 390px;
  max-width: 92vw;
  height: 100%;
  background: #fff;
  box-shadow: -8px 0 24px rgba(0,0,0,.18);
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.panelHeader {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}

.panelTitle {
  font-size: 16px;
  font-weight: 700;
  color: #111827;
}

.panelSub {
  font-size: 12px;
  color: #6b7280;
  margin-top: 3px;
}

.closeBtn {
  border: none;
  background: transparent;
  font-size: 18px;
  cursor: pointer;
  color: #6b7280;
}

.columnSearch {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 9px 10px;
  font-size: 14px;
}

.columnList {
  flex: 1;
  overflow: auto;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
}

.columnOption {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 9px 10px;
  border-bottom: 1px solid #f3f4f6;
  font-size: 13px;
  cursor: pointer;
}

.columnOption span {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.columnOption:hover {
  background: #f9fafb;
}

.panelFooter {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
}
`;
