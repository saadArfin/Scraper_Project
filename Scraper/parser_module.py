from typing import List, Dict
from playwright.sync_api import Page
from config import DATE_RE, INDIAN_STATES


def extract_registered_rows_from_page(page: Page) -> List[Dict]:
    """
    For the CURRENT report page (Registered contractors):
    - Get the text of the main table.
    - Split into lines.
    - Find 'S.No' header line.
    - Build chunks from one S.No line to the next.
    - For each chunk, use pattern-based heuristics to assign:
        S.No., Contractor Name, Address, City/Village, State,
        Mail-Id, Registration Number, Registration Date, Valid up to
    """

 
    table = page.locator("xpath=//table[.//text()[contains(., 'S.No')]]").first
    if table.count() == 0:
        table = page.locator(
            "xpath=//table[.//text()[contains(., 'List of  Registered Contractors')]]"
        ).first
        if table.count() == 0:
            print("    ⚠️ No table with 'S.No.' found on this page")
            return []

    raw_text = table.inner_text()
    normalized = raw_text.replace("\xa0", " ").strip()
    lines = [ln.strip() for ln in normalized.splitlines() if ln.strip()]


    header_start = None
    for idx, ln in enumerate(lines):
        if "S.No" in ln:
            header_start = idx
            break

    if header_start is None:
        print("    ⚠️ 'S.No.' header not found in text lines")
        return []

    # helper: is line a S.No line
    def is_sno_line(txt: str) -> bool:
        txt = txt.strip()
        if not txt:
            return False
        tok = txt.split()[0]
        return tok[0].isdigit()


    data_start = None
    for i in range(header_start + 1, len(lines)):
        if is_sno_line(lines[i]):
            data_start = i
            break

    if data_start is None:
        print("    ⚠️ No S.No. data line found after header")
        return []

    data_lines = lines[data_start:]


    chunks = []
    current = []
    for ln in data_lines:
        if ln.startswith("Total  Registered Contractors") or ln.startswith(
            "Total Registered Contractors"
        ):
            break
        if is_sno_line(ln):
            if current:
                chunks.append(current)
            current = [ln]
        else:
            current.append(ln)
    if current:
        chunks.append(current)

    rows: List[Dict] = []

    for chunk in chunks:
        
        if len(chunk) < 3:
            continue

        sno = chunk[0]
        contractor_name = chunk[1]
        tail = chunk[2:]

        valid_idx = None
        regdate_idx = None
        for i in range(len(tail) - 1, -1, -1):
            if DATE_RE.fullmatch(tail[i]):
                if valid_idx is None:
                    valid_idx = i
                elif regdate_idx is None:
                    regdate_idx = i
                    break

        mail_idx = None
        search_upto = (
            regdate_idx
            if regdate_idx is not None
            else (valid_idx if valid_idx is not None else len(tail))
        )
        for i in range(search_upto - 1, -1, -1):
            if "@" in tail[i]:
                mail_idx = i
                break

        regnum_idx = None
        before_dates = min(
            [idx for idx in [regdate_idx, valid_idx] if idx is not None] or [len(tail)]
        )
        for i in range(before_dates - 1, -1, -1):
            if i == mail_idx:
                continue
            txt = tail[i]
            if any(ch.isdigit() for ch in txt):
                regnum_idx = i
                break

    
        state_idx = None
        up_to = min(
            [idx for idx in [mail_idx, regnum_idx] if idx is not None] or [len(tail)]
        )
        for i in range(up_to - 1, -1, -1):
            txt = tail[i].strip()
            upper = txt.upper()
            if upper in INDIAN_STATES:
                state_idx = i
                break
            if len(upper) <= 15 and upper.isalpha() and upper == txt.upper():
                state_idx = i
                break

        city_idx = None
        if state_idx is not None and state_idx > 0:
            city_idx = state_idx - 1


        if city_idx is not None and city_idx > 0:
            address_lines = tail[:city_idx]
        else:
            address_lines = []

        address = " ".join(address_lines).strip()

        # safe getters
        def safe_get(idx):
            if idx is None:
                return ""
            if 0 <= idx < len(tail):
                return tail[idx]
            return ""

        city = safe_get(city_idx)
        state = safe_get(state_idx)
        mail_id = safe_get(mail_idx)
        reg_num = safe_get(regnum_idx)
        reg_date = safe_get(regdate_idx)
        valid_upto = safe_get(valid_idx)

        row = {
            "S.No.": sno,
            "Contractor Name": contractor_name,
            "Address": address,
            "City/Village": city,
            "State": state,
            "Mail-Id": mail_id,
            "Registration Number": reg_num,
            "Registration Date": reg_date,
            "Valid up to": valid_upto,
        }
        rows.append(row)

    print(f"    ✅ Extracted {len(rows)} rows from this page")
    return rows
