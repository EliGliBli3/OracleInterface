import statistics
from math import trunc
from numbers import Number

from logger import log


def is_null_or_whitespace(value: str):
    return value is None or value.strip() == ""

def try_or(func, default=None, exc=Exception):
    try: return func()
    except exc as e:
        log(f"Failed to fetch value for {func}. Returning default {default}\nException: {e}")
        return default

def avg(values: list[float]):
    return sum(values) / len(values) if values else 0

def med(values: list[float]):
    return statistics.median(values) if values else 0

def sec_to_mmss(seconds: float):
    minutes, seconds = divmod(seconds, 60)
    return f"{int(minutes):02d}:{int(round(seconds))}"

def fetch_excel_column(col_name: str, ):
    with p.expect_download() as dl_info:
        p.get_by_role("img", name="Export to Excel", exact=True).click()
    dl = dl_info.value
    dl_path = Path("temp/quality_issues/issues.xls")

    dl_path.unlink(missing_ok=True)
    dl.save_as(dl_path)

    tables = pd.read_html(dl_path)
    return tables[0]['Number']


