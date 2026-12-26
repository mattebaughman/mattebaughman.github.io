# Presentations

Each file in this directory is JSON with the following fields.
The files will be automatically parsed to generate the static page.

```json
{
    "title": "Presentation Title",
    "location": "FunConf 2022",
    "poster": null,
    "slides": null,
    "video": null,
    "event": null,
    "event_label": null,
    "year": 2020,
    "month": 11
}
```

`event` is an optional link to the organizer's page, and `event_label` is the text shown for it, such as `Abstract`.
Leave out any link that should not appear.
