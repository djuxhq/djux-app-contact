# Djux App: Contact

Contact form submissions and lead capture.

## Install

Add `contact` to `INSTALLED_APPS`, include `contact.urls`,
and run migrations.

```python
INSTALLED_APPS += ["contact"]
urlpatterns += [path("api/contact/", include("contact.urls"))]
```

## API

- `GET /api/contact/contact/` - list records
- `POST /api/contact/contact/` - create a record
- `GET /api/contact/contact/<slug>/` - retrieve a record
- `PUT/PATCH /api/contact/contact/<slug>/` - update a record
- `DELETE /api/contact/contact/<slug>/` - delete a record

The primary model is `ContactLead`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
