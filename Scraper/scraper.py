from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
import pandas as pd
import time

from config import (
    URL,
    STATUS_LABEL,
    STATUS_SELECTOR,
    CLASS_SELECT_SELECTOR,
    CLASS_OPTIONS,
    WORK_SELECT_SELECTOR,
    WORK_OPTIONS,
    SUBMIT_BUTTON_SELECTOR,
    OUTPUT_CSV,
    HEADERS,
)

from parser_module import extract_registered_rows_from_page


def run_registered_only(headless: bool = False):
    all_rows = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        page.set_default_timeout(20000)

        for class_label, class_value in CLASS_OPTIONS:
            for work_label, work_value in WORK_OPTIONS:
                combo_name = f"{STATUS_LABEL} | {class_label} | {work_label}"
                print("\n---- SCRAPING:", combo_name, "----")

                # Reload base page
                page.goto(URL)
                try:
                    page.wait_for_load_state("networkidle")
                except PWTimeout:
                    print("  ⚠️ base page networkidle timeout")
                time.sleep(1)

                try:
                    page.click(STATUS_SELECTOR)
                except Exception as e:
                    print("  ⚠️ Cannot click status radio:", e)
                    try:
                        page.evaluate(f"document.querySelector('{STATUS_SELECTOR}').checked = true")
                    except Exception as e2:
                        print("  ❌ Cannot set status by JS either:", e2)
                        continue

                try:
                    page.select_option(CLASS_SELECT_SELECTOR, value=class_value)
                except Exception as e:
                    print("  ⚠️ Cannot select class", class_label, class_value, ":", e)
                    continue

                try:
                    page.select_option(WORK_SELECT_SELECTOR, value=work_value)
                except Exception as e:
                    print("  ⚠️ Cannot select work", work_label, work_value, ":", e)
                    continue

                try:
                    page.click(SUBMIT_BUTTON_SELECTOR)
                except Exception as e:
                    print("  ⚠️ Submit click failed:", e)
                    continue

                try:
                    page.wait_for_load_state("networkidle", timeout=30000)
                except PWTimeout:
                    print("  ⚠️ networkidle timeout, continuing anyway")
                time.sleep(2)

                print("  📄 Scraping FIRST PAGE text for this combo...")
                rows = extract_registered_rows_from_page(page)

                if not rows:
                    print("    ⚠️ No data parsed for this combo.")
                    continue

                for r in rows:
                    r["source_status"] = STATUS_LABEL
                    r["source_class"] = class_label
                    r["source_work"] = work_label
                    all_rows.append(r)

        browser.close()

    if not all_rows:
        print("No rows scraped at all.")
        return

    df = pd.DataFrame(all_rows)

    meta_cols = ["source_status", "source_class", "source_work"]
    cols = meta_cols + HEADERS


    for c in df.columns:
        if c not in cols:
            cols.append(c)
    df = df.reindex(columns=cols)


    if {"Contractor Name", "Registration Number"}.issubset(df.columns):
        df = df.drop_duplicates(
            subset=["Contractor Name", "Registration Number", "source_class", "source_work"],
            keep="first",
        )

    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"\n✅ Saved {OUTPUT_CSV} with {len(df)} rows")


if __name__ == "__main__":
    run_registered_only(headless=False)
