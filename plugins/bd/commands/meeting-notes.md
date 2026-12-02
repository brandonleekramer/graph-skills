---
description: Log meeting notes to the Notion BD Tracker
argument-hint: [meeting title or notes]
---

Create a new entry in The Graph BD Tracker Notion database from the meeting notes or transcript provided.

If the user provided a file path as an argument, read that file with @$1. Otherwise, use the text the user provided after the command.

## Steps

1. Parse the meeting content to extract:
   - Meeting title (or infer one from the content)
   - Date of the meeting (default to today if not mentioned)
   - Attendees mentioned
   - Key discussion points
   - Decisions made
   - Action items with owners

2. Create a new page in The Graph BD Tracker Notion database with:
   - **Title**: the meeting title
   - **Date**: the meeting date
   - **Attendees** relation: match any mentioned attendees to existing entries in the tracker
   - **Organizations** relation: match any mentioned organizations to existing entries

3. Add the structured meeting notes as the page content, organized into sections:
   - Summary (2-3 sentences)
   - Key Discussion Points
   - Decisions
   - Action Items (with owners and due dates if mentioned)

4. Confirm to the user what was created and provide a link to the new Notion page.

If attendee or organization names don't match existing Notion relations, ask the user which option to select rather than guessing.
