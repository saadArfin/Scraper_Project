import fs from "fs";
import path from "path";
import { parse } from "csv-parse/sync";

export type Contractor = {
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

let cache: Contractor[] | null = null;

export function getAllContractors(): Contractor[] {
  if (cache) return cache;

  const csvPath = path.join(process.cwd(), "data", "contractors.csv");
  const file = fs.readFileSync(csvPath, "utf-8");

  const records: any[] = parse(file, {
    columns: true,
    skip_empty_lines: true,
  });

  cache = records.map((r) => ({
    source_status: r["source_status"] ?? "",
    source_class: r["source_class"] ?? "",
    source_work: r["source_work"] ?? "",
    sno: r["S.No."] ?? "",
    name: r["Contractor Name"] ?? "",
    address: r["Address"] ?? "",
    city: r["City/Village"] ?? "",
    state: r["State"] ?? "",
    email: r["Mail-Id"] ?? "",
    regNumber: r["Registration Number"] ?? "",
    regDate: r["Registration Date"] ?? "",
    validUpto: r["Valid up to"] ?? "",
  }));

  return cache;
}
