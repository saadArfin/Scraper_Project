import { NextResponse } from "next/server";
import { getAllContractors } from "@/lib/contractors";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);

  const page = parseInt(searchParams.get("page") ?? "1", 10);
  const pageSize = parseInt(searchParams.get("pageSize") ?? "20", 10);
  const cls = searchParams.get("class") ?? "";   // AA, A, B...
  const work = searchParams.get("work") ?? "";   // All, Civil...
  const q = (searchParams.get("q") ?? "").toLowerCase(); // search

  let data = getAllContractors();

  if (cls) {
    data = data.filter((c) => c.source_class === cls);
  }

  if (work) {
    data = data.filter((c) => c.source_work === work);
  }

  if (q) {
    data = data.filter(
      (c) =>
        c.name.toLowerCase().includes(q) ||
        c.city.toLowerCase().includes(q) ||
        c.address.toLowerCase().includes(q)
    );
  }

  const total = data.length;
  const start = (page - 1) * pageSize;
  const pageData = data.slice(start, start + pageSize);

  return NextResponse.json({
    data: pageData,
    total,
    page,
    pageSize,
  });
}
