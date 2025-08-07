from calendar_wrapper import CalendarToolWrapper


class CalendarTool:
    def __init__(self):
        self.wrapper = CalendarToolWrapper()

    def add_deadline(self, title, deadline_str, description=""):
        """
        Add an all-day event to Google Calendar.

        Args:
            title (str): Event title (e.g., scholarship name).
            deadline_str (str): Deadline like "October 15, 2025" or "October 2025".
            description (str): Optional event description.

        Returns:
            dict: { "status": "success", "event_id": ... } or { "status": "error", "message": ... }
        """
        try:
            event_id = self.wrapper.create_due_date_event(title, deadline_str, description)
            return {"status": "success", "event_id": event_id}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def get_upcoming_events(self, max_results=5):
        """
        Fetch upcoming calendar events.

        Args:
            max_results (int): How many events to fetch.

        Returns:
            list of event dicts or {"status": "error", "message": ...}
        """
        try:
            events_result = self.wrapper.service.events().list(
                calendarId='primary',
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            return events_result.get('items', [])
        except Exception as e:
            return {"status": "error", "message": str(e)}


class Calendar:
    pass



