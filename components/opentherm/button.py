import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import button
from esphome.const import CONF_ID, ICON_RESTART, CONF_TYPE
from . import opentherm_ns, OpenthermComponent

CONF_OPENTHERM_ID = "opentherm_id"

DEPENDENCIES = ["opentherm"]
CODEOWNERS = ["@sakrut"]

CONF_TYPE_RESET = "reset"
CONF_TYPE_RESETMINTIME = "reset_min_off_time"

OpenthermResetButton = opentherm_ns.class_(
    "OpenthermResetButton", button.Button, cg.Component
)
ResetMinTime = opentherm_ns.class_(
    "ResetMinTime", button.Button, cg.Component
)

_BASE_SCHEMA = cv.Schema(
    {
        cv.GenerateID(CONF_OPENTHERM_ID): cv.use_id(OpenthermComponent),
    }
)

CONFIG_SCHEMA = cv.typed_schema(
    {
        CONF_TYPE_RESET: button.button_schema(
            OpenthermResetButton,
            icon=ICON_RESTART,
        ).extend(_BASE_SCHEMA),
        CONF_TYPE_RESETMINTIME: button.button_schema(
            ResetMinTime,
            icon=ICON_RESTART,
        ).extend(_BASE_SCHEMA),
    },
    key=CONF_TYPE,
    default_type=CONF_TYPE_RESET,
)

async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await button.register_button(var, config)
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_OPENTHERM_ID])
    cg.add(var.set_parent(parent))
