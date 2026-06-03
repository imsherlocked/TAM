import React from "react";
const OPERATORS = [
  { value: "equals", label: "equals" },
  { value: "not_equals", label: "not equals" },
  { value: "starts_with", label: "starts with" },
  { value: "contains", label: "contains" },
  { value: "ends_with", label: "ends with" },
  { value: "gt", label: ">" },
  { value: "gte", label: ">=" },
  { value: "lt", label: "<" },
  { value: "lte", label: "<=" },
];

export default function FilterBar({
  fields,
  filters,
  setFilters,
  onSearch,
  onClear,
  limit,
  setLimit,
  loading,
}) {
  function addRow() {
    const firstField = fields?.[0] || "";
    setFilters([
      ...filters,
      { field: firstField, op: "starts_with", value: "" },
    ]);
  }

  function removeRow(idx) {
    setFilters(filters.filter((_, i) => i !== idx));
  }

  function updateRow(idx, patch) {
    setFilters(filters.map((f, i) => (i === idx ? { ...f, ...patch } : f)));
  }

  return (
    <div className="bar">

      <div className="statusCodes">
      <div className="statusTitle"> Status Codes </div>
      <div class="legend">
          <div class="legend-item">
            {/* <div class="color-box planned"></div> */}
            <span>1 – Initial</span>
          </div>

          <div class="legend-item">
            {/* <div class="color-box closed"></div> */}
            <span>2 – Unmatched</span>
          </div>

          <div class="legend-item">
            {/* <div class="color-box released"></div> */}
            <span>4 – Match-Passed</span>
          </div>

          <div class="legend-item">
            {/* <div class="color-box firm"></div> */}
            <span>5 – ChargeBack-Review</span>
          </div>
          <div class="legend-item">
            {/* <div class="color-box firm"></div> */}
            <span>6 – Approved</span>
          </div>
          <div class="legend-item">
            {/* <div class="color-box firm"></div> */}
            <span>8 – Rejected</span>
          </div>
          <div class="legend-item">
            {/* <div class="color-box firm"></div> */}
            <span>9 – Approved Dist CB</span>
          </div>
        </div>
      </div>

<br></br>

      <div className="top">
        <div className="title">My Searches</div>
        
      </div>
    
    

      <div className="rows">
        {filters.map((f, idx) => (
          <div className="row" key={idx}>
            <select
              value={f.field}
              onChange={(e) => updateRow(idx, { field: e.target.value })}
              className="sel"
            >
              {fields.map((opt) => (
                <option key={opt} value={opt}>
                  {opt}
                </option>
              ))}
            </select>

            <select
              value={f.op}
              onChange={(e) => updateRow(idx, { op: e.target.value })}
              className="sel"
            >
              {OPERATORS.map((op) => (
                <option key={op.value} value={op.value}>
                  {op.label}
                </option>
              ))}
            </select>

            <input
              value={f.value}
              onChange={(e) => updateRow(idx, { value: e.target.value })}
              className="inp"
              placeholder="Value (e.g. 400)"
            />

            <button
              className="iconBtn"
              onClick={() => removeRow(idx)}
              disabled={loading}
              title="Remove"
            >
              ✕
            </button>

            {idx === filters.length - 1 ? (
              <button
                className="iconBtn"
                onClick={addRow}
                disabled={loading}
                title="Add"
              >
                +
              </button>
            ) : (
              <span className="spacer" />
            )}
          </div>
        ))}

        {filters.length === 0 ? (
          <div className="empty">
            No filters added. Click <b>+</b> to add a filter.
            <button className="btnSmall" onClick={addRow} disabled={loading}>
              + Add filter
            </button>
          </div>
        ) : null}
      </div>

      <div className="limitRow">
        {/* <label>
          Limit:&nbsp;
          <input
            type="number"
            min={1}
            max={500}
            value={limit}
            onChange={(e) => setLimit(Number(e.target.value))}
          />
        </label> */}

        <div className="actions">
          <button className="link" onClick={onClear} disabled={loading}>
            Clear all
          </button>

          <button className="btn" onClick={onSearch} disabled={loading}>
            {loading ? "Searching..." : "Search"}
          </button>
        </div>
      </div>

      <style>{css}</style>
    </div>
  );
}

const css = `
.bar{
  background:#fff;
  border:1px solid #e5e7eb;
  border-radius:10px;
  padding:10px 12px;
}
.top{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
}
.title{
  font-weight:600;
  font-size:25px;
  color:#111827;
}
.actions{
  display:flex;
  align-items:center;
  gap:10px;
}
.link{
  background:transparent;
  border:none;
  color:#2563eb;
  cursor:pointer;
  font-size:13px;
}
.btn{
  background:#65a30d;
  color:white;
  border:none;
  padding:8px 14px;
  border-radius:8px;
  font-weight:600;
  cursor:pointer;
}
.btn:disabled,.link:disabled{opacity:.6; cursor:not-allowed;}
.rows{margin-top:10px; display:flex; flex-direction:column; gap:8px;}
.row{
  display:flex;
  align-items:center;
  gap:8px;
}
.sel{
  padding:7px 8px;
  border:1px solid #d1d5db;
  border-radius:8px;
  background:white;
  min-width:160px;
}
.inp{
  padding:7px 8px;
  border:1px solid #d1d5db;
  border-radius:8px;
  min-width:220px;
}
.iconBtn{
  width:34px;
  height:34px;
  border-radius:8px;
  border:1px solid #d1d5db;
  background:#fff;
  cursor:pointer;
  font-weight:700;
}
.spacer{width:34px;}
.empty{
  color:#6b7280;
  font-size:13px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding:8px 0;
}
.btnSmall{
  background:#fff;
  border:1px solid #d1d5db;
  padding:6px 10px;
  border-radius:8px;
  cursor:pointer;
  font-weight:600;
}
.limitRow{
  margin-top:10px;
  color:#111827;
  font-size:13px;
}
.limitRow input{
  width:90px;
  padding:6px 8px;
  border-radius:8px;
  border:1px solid #d1d5db;
}

.legend {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.color-box {
  width: 16px;
  height: 16px;
  border-radius: 4px;
}

.planned {
  background-color: #ffc107;
}

.closed {
  background-color: #595d5994;
}

.released {
  background-color: #4caf50;
}

.firm {
  background-color: #f44111;
}

.statusTitle{
font-weight:400;
  color:#111827;
}

.statusCodes{
padding:8px;
border: 1px solid black;
}

`;
