# Implementation Notes

- Fixed case-sensitive city aliases using lowercase normalization and alias lookup.
- Fixed experience parsing to return the smallest extracted number; fresher/internship roles return 0.
- Fixed duplicate detection using case-insensitive company, title, and normalized city values.
- URL tracking parameters do not affect duplicate identity.
- Added `search()` with fresher, city, and role filters and newest-first sorting.
- Added FastAPI `GET /jobs` with `city`, `q`, and `fresher_only` parameters.
- Added FastAPI and Uvicorn dependencies.
- Original test files were not modified; all 3 tests pass.
- Frontend implementation was not selected.
- Deployment was not performed; API was tested locally.