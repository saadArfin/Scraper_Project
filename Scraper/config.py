import re

URL = "https://phedpms.rajasthan.gov.in/private/public/ContractorList_ClassWise_pd.aspx"

STATUS_LABEL = "Registered contractors"
STATUS_SELECTOR = "#ctl00_CPHolder_rblcontstatus_0" 


CLASS_SELECT_SELECTOR = "#ctl00_CPHolder_ddl_cid"
CLASS_OPTIONS = [
    ("AA", "1"),
    ("A",  "2"),
    ("B",  "3"),
    ("C",  "4"),
    ("D",  "5"),
    ("Other Agencies", "7"),
]


WORK_SELECT_SELECTOR = "#ctl00_CPHolder_ddl_category"
WORK_OPTIONS = [
    ("All", "0"),
    ("Civil", "1"),
    ("Civil and Drilling", "2"),
    ("Electrical", "3"),
    ("Furniture and Joinery", "4"),
    ("Sanitary and Plumbing", "5"),
]

SUBMIT_BUTTON_SELECTOR = "#ctl00_CPHolder_btnsumit"

REPORTVIEWER_NEXT_SELECTOR = "#ctl00_CPHolder_ReportViewer1_ctl05_ctl00_Next"


HEADERS = [
    "S.No.",
    "Contractor Name",
    "Address",
    "City/Village",
    "State",
    "Mail-Id",
    "Registration Number",
    "Registration Date",
    "Valid up to",
]

OUTPUT_CSV = "contractors.csv"


DATE_RE = re.compile(r"\d{1,2}-[A-Za-z]{3}-\d{4}")

INDIAN_STATES = {
    "RAJASTHAN", "DELHI", "GUJARAT", "MAHARASHTRA", "TAMIL NADU",
    "TELANGANA", "ANDHRA PRADESH", "UTTAR PRADESH", "HARYANA",
    "PUNJAB", "KARNATAKA", "MADHYA PRADESH", "BIHAR", "ODISHA",
    "JHARKHAND", "WEST BENGAL", "ASSAM", "KERALA", "CHHATTISGARH",
    "HIMACHAL PRADESH", "UTTARAKHAND", "TRIPURA", "MANIPUR",
    "MIZORAM", "MEGHALAYA", "NAGALAND", "SIKKIM", "GOA",
}
