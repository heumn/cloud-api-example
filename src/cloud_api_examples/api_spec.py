from enum import Enum


class ApiEndpoints(Enum):
    GetChargerInfo = "/charging-station"
    SetCurrentLimit = "/charging-station/set-limited-charging-profile"
    # ClearCurrentLimit = "/charging-station/clear-current-limit"
    SetChargingProfile = "/charging-station/set-charging-profile"
    ClearChargingProfile = "/charging-station/clear-charging-profile"
    OcppCommandResult = "/ocpp-command-result/{apiCorrelationToken}"
