from datetime import date
from dateutil.relativedelta import relativedelta


def current_month():
    return date.today().strftime("%Y-%m")


def month_to_date_range(month: str):
    """
    month = 'YYYY-MM'
    returns (start_date, end_date)
    """
    start = date.fromisoformat(month + "-01")
    end = start + relativedelta(months=1) - relativedelta(days=1)
    return start.isoformat(), end.isoformat()


def next_month(month: str):
    d = date.fromisoformat(month + "-01")
    return (d + relativedelta(months=1)).strftime("%Y-%m")
