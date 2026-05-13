// src/components/ExcelGrid.jsx
import React from "react";
import { useVirtualizer } from "@tanstack/react-virtual";

/**
 * Excel-like grid that:
 * - Preserves exact Excel column order (supports duplicate header names)
 * - Uses CSS Grid with fixed column widths so header + rows align perfectly
 * - Right-aligns numeric columns with tabular numbers (Excel-style)
 * - Virtualizes rows for performance
 */

function safeCell(value) {
  if (value === null || value === undefined) return "";
  // stringify objects (rare, but keeps UI from exploding)
  if (typeof value === "object") return JSON.stringify(value);
  return String(value);
}

// Heuristic: treat these headers as numeric columns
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

export default function ExcelGrid({ columns, rows }) {
  // Build column meta (unique id per index to support duplicate header names)
  const colMeta = React.useMemo(() => {
    return (columns || []).map((header, idx) => {
      const numeric = isNumericColumn(header);
      return {
        id: `col_${idx}`,
        header: String(header ?? ""),
        index: idx,
        numeric,
        // fixed widths: tweak as needed
        width: numeric ? 150 : 220,
      };
    });
  }, [columns]);

  // grid template (same for header + every row => perfect alignment)
  const gridTemplateColumns = React.useMemo(() => {
    return colMeta.map((c) => `${c.width}px`).join(" ");
  }, [colMeta]);

  // Virtualize rows (body only)
  const parentRef = React.useRef(null);

  const rowVirtualizer = useVirtualizer({
    count: rows?.length ?? 0,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 34,
    overscan: 12,
  });

  const virtualItems = rowVirtualizer.getVirtualItems();
  const totalSize = rowVirtualizer.getTotalSize();

  return (
    <div className="gridRoot">
      <div className="toolbar">
        <div className="meta">
          <span>
            <b>Rows:</b> {rows?.length ?? 0}
          </span>
          <span>
            <b>Columns:</b> {columns?.length ?? 0}
          </span>
        </div>
        <div className="hint">Scroll horizontally like Excel</div>
      </div>

      <div className="tableWrap" ref={parentRef}>
        {/* Sticky Header */}
        <div
          className="headerRow"
          style={{
            gridTemplateColumns,
          }}
        >
          {colMeta.map((col) => (
            <div
              key={col.id}
              className={`cell headerCell ${col.numeric ? "num" : ""}`}
              title={col.header}
            >
              {col.header}
            </div>
          ))}
        </div>

        {/* Virtualized Body */}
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
                {colMeta.map((col) => (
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
}

.hint {
  color: #6b7280;
  font-size: 13px;
}

.tableWrap {
  flex: 1;
  overflow: auto;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  background: white;
  position: relative;
}

/* IMPORTANT: header + row both use CSS Grid with the same template */
.headerRow {
  position: sticky;
  top: 0;
  z-index: 2;
  display: grid;
  width: max-content;
  background: #f9fafb;
  border-bottom: 1px solid #e5e7eb;
}

/* each row is also a grid with same columns */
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
}

.headerCell {
  font-weight: 600;
  user-select: none;
  background: #f9fafb;
}

.dataCell {
  background: transparent;
}

.dataRow.even {
  background: #ffffff;
}

.dataRow.odd  {
  background: #fcfcfd;
}

/* Excel-like numeric alignment */
.num {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}
`;
