# Copyright (C) 2026 dale-sharp
# SPDX-License-Identifier: AGPL-3.0-or-later
"""SA EzyCheck: South Australian vehicle registration expiry and status by plate."""

from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir

from .const import DOMAIN, entity_unique_id, persistent_fetch_failure_issue_id
from .coordinator import SaEzycheckCoordinator

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.CALENDAR,
    Platform.SENSOR,
]

# Entities removed from the integration, as (platform, key). The inspection expired flag
# read YES whether or not an inspection applied. Their registry entries are removed on
# setup, so they do not linger as unavailable entities.
RETIRED_ENTITIES: tuple[tuple[str, str], ...] = (
    ("binary_sensor", "inspection_expired"),
)

# Typed config entry alias; runtime_data holds the coordinator.
type SaEzycheckConfigEntry = ConfigEntry[SaEzycheckCoordinator]


async def async_setup_entry(hass: HomeAssistant, entry: SaEzycheckConfigEntry) -> bool:
    """Set up the integration from a config entry."""
    coordinator = SaEzycheckCoordinator(hass, entry)
    # A failed fetch raises ConfigEntryNotReady, so Home Assistant retries the setup. A
    # plate the service refuses raises ConfigEntryError instead, which stops it.
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    _remove_retired_entities(hass, entry, coordinator)

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


def _remove_retired_entities(
    hass: HomeAssistant,
    entry: SaEzycheckConfigEntry,
    coordinator: SaEzycheckCoordinator,
) -> None:
    """Remove the registry entries of entities this integration no longer provides."""
    registry = er.async_get(hass)
    for device_id in coordinator.data.devices:
        for platform, key in RETIRED_ENTITIES:
            if entity_id := registry.async_get_entity_id(
                platform, DOMAIN, entity_unique_id(entry.entry_id, device_id, key)
            ):
                registry.async_remove(entity_id)


async def async_unload_entry(hass: HomeAssistant, entry: SaEzycheckConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_remove_entry(hass: HomeAssistant, entry: SaEzycheckConfigEntry) -> None:
    """Clear the repair issue of a removed config entry, so it cannot linger."""
    ir.async_delete_issue(
        hass, DOMAIN, persistent_fetch_failure_issue_id(entry.entry_id)
    )
