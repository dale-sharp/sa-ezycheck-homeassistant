# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added

- README screenshots of an example dashboard and the registration calendar.

---

## [0.2.0] - 2026-12-02

### Added

- Brand icon and logo for the integration, by Amber McMahon.
- The integration now declares the `platinum` quality scale in `manifest.json`, and the
  `brands` rule in `quality_scale.yaml` is done.

### Changed

- Refreshed the development and CI dependencies. Nothing in the shipped integration
  changes.
  - `ruff` 0.17.3 to 0.17.6 and `ty` 0.0.95 to 0.0.110. The `ty` rule
    `invalid-property-type-override` is now named `incompatible-property-override` in
    `pyproject.toml`.
  - `astral-sh/setup-uv` 10.3.2 to 10.4.0 and `softprops/action-gh-release` 3.0.3 to
    3.0.4 in the workflows.
  - The pinned `home-assistant/actions/hassfest` commit in the Validate workflow.

### Removed

- The `inspection expired` binary sensor. The service reports `inspectionExpired` as `YES`
  for ordinary and heavy vehicles alike, even when no inspection date is set, so the value
  carries no information. The entity is removed from the entity registry on the next
  restart or reload. The inspection due sensor and calendar are unchanged.

---

## [0.1.1] - 2026-11-02

### Changed

- The text of the repair issue for repeated failed updates no longer says the service is
  unreachable, because a refused plate or a reply that cannot be read fails updates too.
  The error for a plate that is no longer accepted now says to reconfigure the plate or
  reload the entry.
- Refreshed the locked development dependencies. Nothing in the shipped integration
  changes.
  - `homeassistant` 2026.10.3 to 2026.10.4 and `pytest-homeassistant-custom-component`
    0.13.374 to 0.13.375, so the tests now run against Home Assistant 2026.10.4.
  - `ruff` 0.17.2 to 0.17.3 and `ty` 0.0.91 to 0.0.95.
  - Transitive updates, among them `grpcio` 1.85.1, `multidict` 7.2.1, `boto3` and
    `botocore` 1.43.123, `pytz` and `tzdata` 2026.6, `sentence-stream` 1.4.0, the `nab`
    packages 0.0.23, and the Bluetooth packages `pyobjc` 13.0 and `winrt` 4.1.0 or
    10.0.28000.2957.

### Fixed

- Diagnostics no longer show the plate in the last error message, and a failed request no
  longer puts the plate in the error text or the debug log.
- A registration expiry date in an unexpected format now fails the update, so the entities
  show as unavailable, instead of being reported as an unregistered vehicle. This holds
  for every record the service returns for a plate, and `UNREGISTERED` is recognised in
  any case.
- Adding or reconfiguring a vehicle whose reply cannot be read now says so, with the
  reason in the log. It used to report a network problem.
- A plate the service refuses now stops the setup with an error. It used to be retried
  every few minutes without end. Reloading the entry or restarting Home Assistant tries
  again.
- The repair issue for repeated failed updates now clears after a reload and when the
  entry is removed. It used to stay until Home Assistant restarted.

---

## [0.1.0] - 2026-10-25

### Added

- Initial release: track a South Australian vehicle's registration by plate, using the
  public registration check. The endpoint is undocumented and may change at any time.
- Setup by plate number, validated against the South Australian plate formats (custom,
  Japanese, personalised, classic, standard, premium, heavy vehicle, pre-1966 numeric and
  taxi) and then confirmed with the service. One entry and device per vehicle.
- Reconfigure flow to correct the plate, and an options flow for the scan interval
  (default 12 hours, minimum 60 minutes).
- Sensors: registration expiry date, days until expiry, inspection due date, make, body
  type, colour, CTP insurer, plate type, premium class and masked VIN (disabled by
  default).
- Binary sensors: registered, incident, pending suspension and inspection expired
  (disabled by default).
- Calendars with an all-day event for the registration expiry and, disabled by default,
  the inspection due date.
- Diagnostics with the plate, title and VIN digits redacted, and a repair issue after
  repeated failed updates.
- `quality_scale.yaml` covering every Integration Quality Scale rule. `brands` is still
  open until the placeholder icon is replaced.
