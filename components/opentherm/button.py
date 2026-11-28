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
OpenthermResetMinTimeButton = opentherm_ns.class_(
    "ResetMinTime", button.Button, cg.Component
)

BUTTON_TYPES = {
    CONF_TYPE_RESET: OpenthermResetButton,
    CONF_TYPE_RESETMINTIME: OpenthermResetMinTimeButton,
}



CONFIG_SCHEMA = button.button_schema(
    OpenthermResetButton,
    icon=ICON_RESTART,
).extend(
    {
        cv.GenerateID(CONF_OPENTHERM_ID): cv.use_id(OpenthermComponent),
        cv.Optional(CONF_TYPE, default=CONF_TYPE_RESET): cv.one_of(
            *BUTTON_TYPES.keys(), lower=True),
        }
)


async def to_code(config):
    button_cls = BUTTON_TYPES[config[CONF_TYPE]]
    var = cg.new_Pvariable(config[CONF_ID])
    await button.register_button(var, config)
    await cg.register_component(var, config)

    parent = await cg.get_variable(config[CONF_OPENTHERM_ID])
    cg.add(var.set_parent(parent))
