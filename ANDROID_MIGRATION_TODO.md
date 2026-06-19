# ShelfMate Android Migration Todo

This checklist breaks the migration from the current Flask web application into a Flask API backend plus a native/mobile Android client.

## Phase 1: Backend Preparation

Goal: keep the current web app working while adding a mobile-friendly API layer.

- [ ] Keep the existing Flask template-based web application unchanged.
- [ ] Create a new API package at `app/routes/api/`.
- [ ] Register a new `api_bp` blueprint in `app/__init__.py`.
- [ ] Add consistent JSON response helpers.
- [ ] Add API error responses for validation errors, auth failures, 404s, and server errors.
- [ ] Add serializers for:
  - [ ] `Student`
  - [ ] `Book`
  - [ ] `Transaction`
  - [ ] `StudentUpdateRequest`
- [ ] Reuse existing models and business rules instead of duplicating logic.

## Phase 2: Mobile Authentication

Goal: add authentication that works cleanly for Android.

- [ ] Add token-based authentication, preferably JWT.
- [ ] Add `POST /api/auth/register`.
- [ ] Add `POST /api/auth/login`.
- [ ] Add `GET /api/me`.
- [ ] Add API role checks for students and admins.
- [ ] Keep browser login separate from mobile API login.
- [ ] Store passwords exactly as the current app does using Werkzeug password hashing.

## Phase 3: Student API

Goal: expose all student workflows through JSON endpoints.

- [ ] Add `GET /api/student/dashboard`.
- [ ] Add `GET /api/books`.
- [ ] Support book search.
- [ ] Support department filtering.
- [ ] Support sorting.
- [ ] Support pagination.
- [ ] Add `POST /api/books/{book_id}/request`.
- [ ] Add `POST /api/transactions/{txn_id}/request-return`.
- [ ] Add `POST /api/student/profile-update`.
- [ ] Support multipart profile image upload.
- [ ] Return clear status messages for unavailable books, duplicate active requests, and pending profile updates.

## Phase 4: Admin API

Goal: expose all admin workflows through secured JSON endpoints.

- [ ] Add `GET /api/admin/dashboard`.
- [ ] Add `POST /api/admin/students/{student_id}/approve`.
- [ ] Add `POST /api/admin/students/{student_id}/reject`.
- [ ] Add `GET /api/admin/books`.
- [ ] Add `POST /api/admin/books`.
- [ ] Add `PUT /api/admin/books/{book_id}`.
- [ ] Add `POST /api/admin/requests/{txn_id}/approve`.
- [ ] Add `POST /api/admin/requests/{txn_id}/reject`.
- [ ] Add `POST /api/admin/returns/{txn_id}/confirm`.
- [ ] Add `GET /api/admin/barcode/{barcode}`.
- [ ] Add `GET /api/admin/student-lookup`.
- [ ] Add `POST /api/admin/student-lookup/{student_id}/issue-book`.
- [ ] Add `GET /api/admin/reports`.
- [ ] Add report export support if the mobile app needs downloadable CSV files.
- [ ] Add academic batch update API endpoints.
- [ ] Add overdue reminder API endpoints.

## Phase 5: Android Technology Decision

Goal: choose the mobile stack before building screens.

- [ ] Decide between Flutter, React Native, or Kotlin with Jetpack Compose.
- [ ] Recommended option for this project: Flutter for faster cross-platform UI development.
- [ ] Alternative option: Kotlin with Jetpack Compose for a fully native Android-only app.
- [ ] Confirm whether the Android app needs student-only access or both student and admin access.

## Phase 6: Android Project Setup

Goal: create the mobile app foundation.

- [ ] Create a separate mobile project folder, for example `mobile/`.
- [ ] Add development and production backend URL configuration.
- [ ] Create the API client layer.
- [ ] Add secure token storage.
- [ ] Add app navigation.
- [ ] Add global loading states.
- [ ] Add global error handling.
- [ ] Add login state persistence.
- [ ] Add logout handling.

## Phase 7: Student Android Screens

Goal: build the student-facing Android experience.

- [ ] Welcome screen.
- [ ] Student login screen.
- [ ] Student registration screen.
- [ ] Student dashboard.
- [ ] Book catalog screen.
- [ ] Book search, filter, and sort controls.
- [ ] Book details view.
- [ ] Book request flow with due date selection.
- [ ] My transactions screen.
- [ ] Return request action.
- [ ] Profile screen.
- [ ] Profile update request screen.
- [ ] Profile image picker.

## Phase 8: Admin Android Screens

Goal: build the admin-facing Android experience.

- [ ] Admin login screen.
- [ ] Admin dashboard.
- [ ] Pending student approvals screen.
- [ ] Pending issue requests screen.
- [ ] Pending return requests screen.
- [ ] Book list screen.
- [ ] Add book screen.
- [ ] Edit book screen.
- [ ] Book cover image upload.
- [ ] Student lookup screen.
- [ ] Direct issue book flow.
- [ ] Barcode scanner screen.
- [ ] Barcode transaction detail screen.
- [ ] Overdue books screen.
- [ ] Reminder actions.
- [ ] Reports screen.
- [ ] Academic batch update screen.

## Phase 9: Mobile Device Features

Goal: replace browser workflows with native Android features.

- [ ] Add camera permission.
- [ ] Add barcode or QR scanning library.
- [ ] Add image picker permission.
- [ ] Add image upload handling.
- [ ] Add pull-to-refresh where useful.
- [ ] Add empty states for no books, no requests, no reports, and no transactions.
- [ ] Add client-side form validation.
- [ ] Add network error messages.
- [ ] Add loading indicators for slow API calls.

## Phase 10: Testing

Goal: verify the backend API and Android app together.

- [ ] Test student registration.
- [ ] Test student login.
- [ ] Test admin login.
- [ ] Test unauthorized API access protection.
- [ ] Test pending student approval.
- [ ] Test book listing, search, filters, and sorting.
- [ ] Test book request flow.
- [ ] Test request approval.
- [ ] Test request rejection.
- [ ] Test book issue stock count updates.
- [ ] Test return request flow.
- [ ] Test return confirmation.
- [ ] Test image uploads.
- [ ] Test barcode lookup.
- [ ] Test overdue reminders.
- [ ] Test report filters.
- [ ] Test Android app on emulator.
- [ ] Test Android app on a real phone.

## Phase 11: Deployment

Goal: prepare the backend and Android app for real use.

- [ ] Deploy the Flask backend.
- [ ] Configure production MySQL.
- [ ] Configure production environment variables.
- [ ] Enable HTTPS.
- [ ] Set the Android production API base URL.
- [ ] Build Android APK for testing.
- [ ] Build Android AAB if publishing to Play Store.
- [ ] Run a final full workflow test against the production backend.

## Recommended Build Order

1. Add API blueprint and serializers.
2. Add API authentication.
3. Build student APIs.
4. Build basic Android login and student screens.
5. Build admin APIs.
6. Build admin Android screens.
7. Add barcode scanner and image upload features.
8. Test all workflows.
9. Deploy backend.
10. Build production Android app.
