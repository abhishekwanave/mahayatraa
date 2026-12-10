# Database Schema Inventory

**Engine:** SQLAlchemy 2.0 (`backend/app/database.py`)  
**Local Dev DB:** SQLite (`backend/mahayatra.db`, foreign keys enabled via `PRAGMA foreign_keys=ON`)  
**Supported URLs:** SQLite (default), PostgreSQL (`postgresql+psycopg://`), MySQL (`mysql+pymysql://`)

## Existing Tables (13 Tables)

| Table Name | ORM Model | Primary Key | Foreign Keys | Purpose |
|---|---|---|---|---|
| `destination_categories` | `DestinationCategory` | `id` (String) | — | 9 tourism categories |
| `official_sources` | `OfficialSource` | `id` (String) | — | Verified government/official portals |
| `destinations` | `Destination` | `id` (String) | `category_id -> destination_categories.id` | 75 Maharashtra destinations + JSON metadata |
| `destination_attractions` | `DestinationAttraction` | `id` (Integer) | `destination_id -> destinations.id` (CASCADE) | Attractions & recommended hours per destination |
| `destination_images` | `DestinationImage` | `id` (Integer) | `destination_id -> destinations.id` (CASCADE) | Local photo / SVG URLs + attribution & license |
| `trips` | `Trip` | `id` (String) | — | Saved trip plans |
| `trip_destinations` | `TripDestination` | `id` (Integer) | `trip_id -> trips.id` (CASCADE), `destination_id -> destinations.id` | Ordered destinations in a trip |
| `itinerary_items` | `ItineraryItem` | `id` (Integer) | `trip_id -> trips.id` (CASCADE), `destination_id -> destinations.id` | Day-wise itinerary activities |
| `trip_budgets` | `TripBudget` | `id` (Integer) | `trip_id -> trips.id` (CASCADE, UNIQUE) | 6-category budget breakdown & metadata |
| `trip_members` | `TripMember` | `id` (String) | `trip_id -> trips.id` (CASCADE) | Group expense participants |
| `trip_expenses` | `TripExpense` | `id` (String) | `trip_id -> trips.id` (CASCADE), `paid_by_member_id -> trip_members.id` (CASCADE) | Recorded group expenses |
| `expense_shares` | `ExpenseShare` | `id` (Integer) | `expense_id -> trip_expenses.id` (CASCADE), `member_id -> trip_members.id` (CASCADE) | Per-member split amounts |
| `settlements` | `Settlement` | `id` (String) | `trip_id -> trips.id` (CASCADE), `from_member_id`, `to_member_id -> trip_members.id` | Recorded debt settlements |
| `trip_checklist_items` | `TripChecklistItem` | `id` (String) | `trip_id -> trips.id` (CASCADE) | Packing & preparation checklist items |

*(Note: 14 ORM tables total.)*

## Planned Additive Migration for Upgrade
1. **New table `users`:** `id`, `username`, `email`, `full_name`, `role` (`admin` | `user`), `password_hash` (Argon2), `is_active`, `created_at`, `updated_at`.
2. **Additive column on `trips`:** `owner_user_id` (nullable `String` FK -> `users.id` via `ALTER TABLE trips ADD COLUMN owner_user_id VARCHAR` if missing, preserving all existing saved trips).
