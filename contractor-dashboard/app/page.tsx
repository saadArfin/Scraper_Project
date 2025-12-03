// app/page.tsx
"use client";

import { useEffect, useState } from "react";

type Contractor = {
  source_status: string;
  source_class: string;
  source_work: string;
  sno: string;
  name: string;
  address: string;
  city: string;
  state: string;
  email: string;
  regNumber: string;
  regDate: string;
  validUpto: string;
};

type ApiResponse = {
  data: Contractor[];
  total: number;
  page: number;
  pageSize: number;
};

const CLASSES = ["", "AA", "A", "B", "C", "D", "Other Agencies"];
const WORKS = ["", "All", "Civil", "Civil and Drilling", "Electrical", "Furniture and Joinery", "Sanitary and Plumbing"];

export default function HomePage() {
  const [data, setData] = useState<Contractor[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [pageSize] = useState(20);

  const [cls, setCls] = useState("");
  const [work, setWork] = useState("");
  const [q, setQ] = useState("");
  const [loading, setLoading] = useState(false);

  const maxPage = Math.max(1, Math.ceil(total / pageSize));

  async function fetchData(p = page, overrideFilters = false) {
    setLoading(true);
    const params = new URLSearchParams({
      page: p.toString(),
      pageSize: pageSize.toString(),
    });

    if (cls) params.set("class", cls);
    if (work) params.set("work", work);
    if (q) params.set("q", q);

    const res = await fetch(`/api/contractors?${params.toString()}`);
    const json: ApiResponse = await res.json();

    setData(json.data);
    setTotal(json.total);
    setPage(json.page);
    setLoading(false);
  }

  
  useEffect(() => {
    fetchData(1, true);
  }, [cls, work, q]);

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 flex flex-col items-center px-4 py-8">
      <div className="w-full max-w-6xl">
        <h1 className="text-3xl font-bold mb-6">
          Registered Contractors Dashboard
        </h1>

        
        <div className="mb-4 flex flex-wrap gap-3 items-end">
          <div className="flex flex-col">
            <label className="text-sm mb-1">Contractor Class</label>
            <select
              className="bg-slate-900 border border-slate-700 rounded px-3 py-2 text-sm"
              value={cls}
              onChange={(e) => setCls(e.target.value)}
            >
              {CLASSES.map((c) => (
                <option key={c} value={c}>
                  {c || "All classes"}
                </option>
              ))}
            </select>
          </div>

          <div className="flex flex-col">
            <label className="text-sm mb-1">Registered for Works</label>
            <select
              className="bg-slate-900 border border-slate-700 rounded px-3 py-2 text-sm"
              value={work}
              onChange={(e) => setWork(e.target.value)}
            >
              {WORKS.map((w) => (
                <option key={w} value={w}>
                  {w || "All work types"}
                </option>
              ))}
            </select>
          </div>

          <div className="flex flex-col flex-1 min-w-[200px]">
            <label className="text-sm mb-1">Search (name / city / address)</label>
            <input
              className="bg-slate-900 border border-slate-700 rounded px-3 py-2 text-sm"
              placeholder="e.g. Jaipur, SPML..."
              value={q}
              onChange={(e) => setQ(e.target.value)}
            />
          </div>
        </div>

        
        <div className="rounded-xl border border-slate-800 overflow-hidden bg-slate-900/60 shadow-lg">
          <div className="flex justify-between items-center px-4 py-2 border-b border-slate-800 text-sm">
            <div>
              Showing page {page} of {maxPage} ({total} contractors)
            </div>
            {loading && <div className="text-xs text-slate-400">Loading...</div>}
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-slate-900/80">
                <tr>
                  <th className="px-3 py-2 text-left border-b border-slate-800">S.No.</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Name</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Class</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Work</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">City</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">State</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Email</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Reg. No</th>
                  {/* <th className="px-3 py-2 text-left border-b border-slate-800">Reg. Date</th>
                  <th className="px-3 py-2 text-left border-b border-slate-800">Valid up to</th> */}
                </tr>
              </thead>
              <tbody>
                {data.length === 0 && !loading && (
                  <tr>
                    <td colSpan={10} className="px-3 py-4 text-center text-slate-400">
                      No contractors found for selected filters.
                    </td>
                  </tr>
                )}

                {data.map((c) => (
                  <tr key={`${c.regNumber}-${c.sno}`} className="odd:bg-slate-900 even:bg-slate-900/60">
                    <td className="px-3 py-2 align-top">{c.sno}</td>
                    <td className="px-3 py-2 align-top">
                      <div className="font-medium">{c.name}</div>
                      <div className="text-xs text-slate-400 max-w-xs truncate">
                        {c.address}
                      </div>
                    </td>
                    <td className="px-3 py-2 align-top">{c.source_class}</td>
                    <td className="px-3 py-2 align-top">{c.source_work}</td>
                    <td className="px-3 py-2 align-top">{c.city}</td>
                    <td className="px-3 py-2 align-top">{c.state}</td>
                    <td className="px-3 py-2 align-top">
                      <a
                        href={`mailto:${c.email}`}
                        className="text-blue-400 hover:underline break-all"
                      >
                        {c.email}
                      </a>
                    </td>
                    <td className="px-3 py-2 align-top">{c.regNumber}</td>
                    {/* <td className="px-3 py-2 align-top">{c.regDate}</td>
                    <td className="px-3 py-2 align-top">{c.validUpto}</td> */}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="flex justify-between items-center px-4 py-2 border-t border-slate-800 text-sm">
            <div>
              Rows per page: <span className="font-medium">{pageSize}</span>
            </div>
            <div className="flex gap-2">
              <button
                className="px-3 py-1 rounded border border-slate-700 disabled:opacity-40"
                disabled={page <= 1 || loading}
                onClick={() => fetchData(page - 1)}
              >
                Prev
              </button>
              <button
                className="px-3 py-1 rounded border border-slate-700 disabled:opacity-40"
                disabled={page >= maxPage || loading}
                onClick={() => fetchData(page + 1)}
              >
                Next
              </button>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
