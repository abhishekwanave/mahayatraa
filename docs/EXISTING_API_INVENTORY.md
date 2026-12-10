# Existing API Inventory

Base URL (local): `http://127.0.0.1:8000`  
Swagger UI: `http://127.0.0.1:8000/docs` | OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`  
Current Auth: **None** (all endpoints are currently unauthenticated).

## 1. System Health
| Method | Path | Handler | Purpose |
|---|---|---|---|
| `GET` | `/api/health` | `main.py::health_check` | Returns `{status, app, version, knowledge_mode}` |

## 2. Destinations (`/api/destinations`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/destinations/categories` | `destinations.py::list_categories` | `api.getCategories()` |
| `GET` | `/api/destinations/filters` | `destinations.py::list_filter_options` | `api.getFilterOptions()` |
| `GET` | `/api/destinations` | `destinations.py::list_destinations` | `api.getDestinations(params)` |
| `GET` | `/api/destinations/{destination_id}` | `destinations.py::get_destination_detail` | `api.getDestinationDetail(id)` |

## 3. Trips & Smart Planner (`/api/trips`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `POST` | `/api/trips/preview` | `trips.py::preview_trip_plan` | `api.previewTrip(payload)` |
| `POST` | `/api/trips` | `trips.py::create_and_save_trip` | `api.createTrip(payload)` |
| `GET` | `/api/trips` | `trips.py::list_trips` | `api.getTrips(status)` |
| `GET` | `/api/trips/{trip_id}` | `trips.py::get_trip` | `api.getTrip(id)` |
| `PUT` | `/api/trips/{trip_id}` | `trips.py::update_trip` | `api.updateTrip(id, payload)` |
| `POST` | `/api/trips/{trip_id}/regenerate` | `trips.py::regenerate_itinerary` | `api.regenerateTrip(id)` |
| `POST` | `/api/trips/{trip_id}/duplicate` | `trips.py::duplicate_trip` | `api.duplicateTrip(id)` |
| `DELETE` | `/api/trips/{trip_id}` | `trips.py::delete_trip` | `api.deleteTrip(id)` |

## 4. Group Expenses & Settlements (`/api/trips/{trip_id}`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/trips/{trip_id}/members` | `expenses.py::list_members` | `api.getMembers(tripId)` |
| `POST` | `/api/trips/{trip_id}/members` | `expenses.py::add_member` | `api.addMember(tripId, payload)` |
| `DELETE` | `/api/trips/{trip_id}/members/{member_id}` | `expenses.py::delete_member` | `api.deleteMember(tripId, memberId)` |
| `GET` | `/api/trips/{trip_id}/expenses` | `expenses.py::list_expenses` | `api.getExpenses(tripId)` |
| `POST` | `/api/trips/{trip_id}/expenses` | `expenses.py::create_expense` | `api.createExpense(tripId, payload)` |
| `DELETE` | `/api/trips/{trip_id}/expenses/{expense_id}` | `expenses.py::delete_expense` | `api.deleteExpense(tripId, expenseId)` |
| `GET` | `/api/trips/{trip_id}/expenses/summary` | `expenses.py::get_expense_summary` | `api.getExpenseSummary(tripId)` |
| `POST` | `/api/trips/{trip_id}/settlements` | `expenses.py::record_settlement` | `api.recordSettlement(tripId, payload)` |

## 5. Checklists (`/api/checklists`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/checklists/templates` | `checklists.py::list_checklist_templates` | `api.getChecklistTemplates()` |
| `GET` | `/api/checklists/trip/{trip_id}` | `checklists.py::get_trip_checklist` | `api.getTripChecklist(tripId)` |
| `POST` | `/api/checklists/trip/{trip_id}/attach-template` | `checklists.py::attach_template` | `api.attachChecklistTemplate(tripId, templateId)` |
| `POST` | `/api/checklists/trip/{trip_id}/items` | `checklists.py::add_custom_checklist_item` | `api.addChecklistItem(tripId, payload)` |
| `PATCH` | `/api/checklists/items/{item_id}` | `checklists.py::update_checklist_item` | `api.toggleChecklistItem(itemId, is_completed)` |
| `DELETE` | `/api/checklists/items/{item_id}` | `checklists.py::delete_checklist_item` | `api.deleteChecklistItem(itemId)` |

## 6. Calendar (`/api/calendar`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/calendar/events` | `calendar.py::list_calendar_events` | `api.getCalendarEvents(month)` |

## 7. Gallery (`/api/gallery`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/gallery` | `gallery.py::list_gallery` | `api.getGallery(params)` |
| `GET` | `/api/gallery/photo/{destination_id}` | `gallery.py::get_destination_photo` | `DestinationImageView.tsx` / `image_url` |
| `GET` | `/api/gallery/destination/{destination_id}.svg` | `gallery.py::get_destination_svg` | `DestinationImageView.tsx` / `image_url` |
| `GET` | `/api/gallery/fallback/{category_id}.svg` | `gallery.py::get_category_fallback_svg` | `DestinationImageView.tsx` |

## 8. Knowledge / RAG (`/api/knowledge`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/knowledge/status` | `knowledge.py::knowledge_status` | (Diagnostic) |
| `GET` | `/api/knowledge/search` | `knowledge.py::search_knowledge` | `api.searchKnowledge(q, top_k)` |

## 9. Reports (`/api/reports`)
| Method | Path | Handler | Frontend Caller |
|---|---|---|---|
| `GET` | `/api/reports/trip/{trip_id}/pdf` | `reports.py::download_trip_report_pdf` | `api.getTripPdfUrl(tripId)` |
