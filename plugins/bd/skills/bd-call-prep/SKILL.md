---
name: bd-call-prep
description: >
  Prepare for upcoming BD calls and meetings using Google Calendar and Notion data.
  This skill should be used when the user asks to "prep for my call", "prepare for
  my meeting with [company]", "what should I know before my call", "prep me for
  tomorrow's meetings", "call prep", "meeting prep", or any request to get ready
  for an upcoming business development conversation.
version: 0.1.0
---

# BD Call Prep

Prepare briefings for upcoming BD calls by pulling context from Google Calendar and the Notion BD Tracker.

## Process

1. **Identify the meeting(s)**
   - If the user specifies a company or person, search Google Calendar for the next upcoming meeting matching that name
   - If no specific meeting is mentioned, pull all external meetings from Google Calendar for today or the next business day
   - Extract meeting title, time, attendees, and any description/agenda from the calendar event

2. **Research attendees and organizations**
   - For each external attendee, search the Notion BD Tracker for any prior meeting entries involving that person or their organization
   - Summarize the history: how many prior meetings, key topics discussed, any open action items or pending decisions

3. **Build the prep brief**
   - For each meeting, compile a brief containing:
     - Meeting details (title, time, attendees)
     - Organization background from prior Notion entries
     - Summary of last interaction (if any)
     - Open action items or follow-ups from previous meetings
     - Suggested talking points based on the relationship history

## Output Format

Present each meeting prep as a distinct section:

### [Meeting Title] — [Time]
**Attendees:** list of attendees
**Organization:** company name
**Prior interactions:** count and summary of previous meetings
**Last meeting:** date and key takeaways
**Open items:** any unresolved action items
**Suggested talking points:** 2-3 recommended discussion topics

## Notes

- Use Google Calendar MCP tools to fetch calendar events
- Use Notion MCP tools to search the BD Tracker for historical context
- If no prior history exists for an attendee or organization, note that this appears to be a first interaction
- Focus on external meetings — skip internal team standups, 1:1s, etc.
