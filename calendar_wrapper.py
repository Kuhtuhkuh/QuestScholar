import os
from datetime import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.events"]

class CalendarToolWrapper:
    def __init__(self, calendar_id="primary"):
        self.creds = None
        self.service = None
        self.calendar_id = calendar_id
        self.authenticate()

    def authenticate(self):
        if os.path.exists("token.json"):
            self.creds = Credentials.from_authorized_user_file("token.json", SCOPES)
            # Refresh if expired
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            self.creds = flow.run_local_server(port=0)  # <-- Changed here
            with open("token.json", "w") as token:
                token.write(self.creds.to_json())

        self.service = build("calendar", "v3", credentials=self.creds)

    def create_due_date_event(self, name, deadline_str, description=""):
        # Parse date - support 'Month Day, Year' or 'Month Year'
        try:
            deadline_date = datetime.strptime(deadline_str, "%B %d, %Y")
        except ValueError:
            try:
                deadline_date = datetime.strptime(deadline_str, "%B %Y")
            except ValueError:
                raise ValueError(
                    f"Unable to parse deadline '{deadline_str}'. Expected format: 'Month DD, YYYY' or 'Month YYYY'"
                )

        event = {
            "summary": name,
            "description": description,
            # All-day event uses 'date' format (no time)
            "start": {"date": deadline_date.strftime("%Y-%m-%d")},
            "end": {"date": deadline_date.strftime("%Y-%m-%d")},
            "reminders": {
                "useDefault": False,
                "overrides": [
                    {"method": "popup", "minutes": 24 * 60},  # 1 day before
                    {"method": "popup", "minutes": 72 * 60},  # 3 days before
                ],
            },
        }

        event_result = self.service.events().insert(
            calendarId=self.calendar_id, body=event
        ).execute()
        print(f"📅 Event created: {event_result.get('htmlLink')}")
        return event_result.get("id")