# Changelog — l10n_ve_location_cities

## [20.0.1.0.0] - 2026-12-04

### Changed
- Port a Odoo 20: Binaural 20.0 eliminó su modelo `res.country.city`; las ciudades ahora son `res.city` (base_address_extended).
- Se hereda `res.city`; el campo `zipcode` ya existe en el core y se quitó la definición propia.
- Las vistas heredan `base_address_extended.view_city_tree` y `base_address_extended.res_city_view_form`.

## [19.0.2.0.0] - 2026-05-21

### Added
- `zipcode` field (`Código Postal`) on `res.country.city`
- Postal codes for all 31 Venezuelan cities in the data file

## [19.0.1.0.0] - Initial release

### Added
- Venezuelan cities loaded into `res.country.city`
- `municipality_id` and `parish_id` fields with domain filtering
- Onchange logic to auto-populate state, municipality and parish on contacts
