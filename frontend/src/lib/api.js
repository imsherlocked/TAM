const API_BASE = import.meta.env.VITE_API_BASE_URL;

// export async function fetchIndirectSalesLines(limit = 10) {
export async function fetchIndirectSalesLines(page = 1, pageSize = 200) {
  const res = await fetch(`${API_BASE}/indirect-sales-lines?page=${encodeURIComponent(page)}&page_size=${encodeURIComponent(pageSize)}`, {
  // const res = await fetch(`${API_BASE}/indirect-sales-lines`, {
    headers: { Accept: "application/json" },
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }

  const data = await res.json();

  if (!data || !Array.isArray(data.columns) || !Array.isArray(data.rows)) {
    throw new Error("Invalid API response. Expected { columns: string[], rows: any[][] }");
  }

  return data;
}

export async function fetchFilterFields() {
  const res = await fetch(`${API_BASE}/filters/fields`);
  if (!res.ok) throw new Error(await res.text());
  return res.json(); // { fields: [...] }
}

// export async function searchIndirectSalesLines({ limit, filters }) {
//   const res = await fetch(`${API_BASE}/indirect-sales-lines/search`, {
//     method: "POST",
//     headers: { "Content-Type": "application/json", Accept: "application/json" },
//     body: JSON.stringify({ limit, filters }),
//   });
//   if (!res.ok) throw new Error(await res.text());
//   return res.json(); // { columns, rows }
// }

export async function searchIndirectSalesLines({ page = 1, page_size = 500, filters = [] }) {
  const res = await fetch(`${API_BASE}/indirect-sales-lines/search`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify({
      page,
      page_size,
      filters,
    }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }

  const data = await res.json();

  if (!data || !Array.isArray(data.columns) || !Array.isArray(data.rows)) {
    throw new Error(
      "Invalid API response. Expected { columns: string[], rows: any[][], pagination: {...} }"
    );
  }

  return data;
}



export async function exportIndirectSalesLinesCSV({ filters = [] }) {
  const res = await fetch(`${API_BASE}/indirect-sales-lines/export-csv`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "text/csv",
    },
    body: JSON.stringify({
      page: 1,
      page_size: 500,
      filters,
    }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }

  return await res.blob();
}

