"""
Excel Import Module for LifeHub
Handles bulk import of Historical Events and Focus Items from Excel files.

Expected Excel format for Historical Events:
  | Year | Date | Event |
  | 1969 | July 20 | Apollo 11 lands on the Moon |

Expected Excel format for Focus Items:
  | Title |
  | Exercise daily |
  | Read 30 minutes |

Usage:
  from apps.home.excel_import import import_historical_events, import_focus_items
  import_historical_events('/path/to/history.xlsx')
  import_focus_items('/path/to/focus.xlsx')
"""

import pandas as pd
from django.utils import timezone
from apps.history.models import HistoricalEvent
from apps.focus.models import FocusItem, FocusCheck


def import_historical_events(file_path, sheet_name=0):
    """
    Import Historical Events from an Excel file.
    
    Expected columns: Year, Date, Event
    - Year: integer (e.g., 1969)
    - Date: string (e.g., 'July 20')
    - Event: string (description)
    
    Returns: (created_count, skipped_count, errors)
    """
    created = 0
    skipped = 0
    errors = []

    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        # Normalize column names
        df.columns = [c.strip().lower() for c in df.columns]

        required_cols = ['year', 'date', 'event']
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            return 0, 0, [f"Missing required columns: {', '.join(missing)}. Found: {list(df.columns)}"]

        for _, row in df.iterrows():
            try:
                year = int(row['year'])
                date = str(row['date']).strip()
                event = str(row['event']).strip()

                if pd.isna(row['year']) or pd.isna(row['event']) or not event:
                    skipped += 1
                    continue

                _, is_new = HistoricalEvent.objects.get_or_create(
                    year=year,
                    date=date,
                    event=event,
                    defaults={'source': 'excel_import'}
                )
                if is_new:
                    created += 1
                else:
                    skipped += 1
            except Exception as e:
                errors.append(f"Row error: {e}")

    except Exception as e:
        return 0, 0, [f"File read error: {e}"]

    return created, skipped, errors


def import_focus_items(file_path, sheet_name=0):
    """
    Import Focus Items from an Excel file.
    
    Expected columns: Title
    - Title: string (e.g., 'Exercise daily')
    
    Each imported item will automatically get a 21-day check grid.
    
    Returns: (created_count, skipped_count, errors)
    """
    created = 0
    skipped = 0
    errors = []

    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        df.columns = [c.strip().lower() for c in df.columns]

        if 'title' not in df.columns:
            return 0, 0, [f"Missing required column: 'title'. Found: {list(df.columns)}"]

        for _, row in df.iterrows():
            try:
                title = str(row['title']).strip()

                if pd.isna(row['title']) or not title:
                    skipped += 1
                    continue

                item, is_new = FocusItem.objects.get_or_create(
                    title=title,
                    status='pending'
                )
                if is_new:
                    # Auto-generate 21-day check grid
                    for day in range(1, 22):
                        FocusCheck.objects.create(focus_item=item, day_number=day)
                    created += 1
                else:
                    skipped += 1
            except Exception as e:
                errors.append(f"Row error: {e}")

    except Exception as e:
        return 0, 0, [f"File read error: {e}"]

    return created, skipped, errors


# Future: Add more import formats as needed
# def import_movies(file_path): ...
# def import_ideas(file_path): ...
