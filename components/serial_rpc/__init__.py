import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.const import CONF_ID, CONF_LOGGER

try:
    from esphome.components.logger import request_console
except ImportError:  # ESPHome < 2026.12 always allocates a 512-byte RX buffer
    request_console = None

CODEOWNERS = ["@esphome/core"]
DEPENDENCIES = ["logger", "wifi"]
AUTO_LOAD = ["json"]

# Whole JSON-RPC requests (e.g. entity.set with a 255-char text value) arrive
# in one burst between loop() calls, so the console RX buffer must fit them.
CONSOLE_RX_BUFFER_SIZE = 1024

serial_rpc_ns = cg.esphome_ns.namespace("serial_rpc")

SerialRpcComponent = serial_rpc_ns.class_("SerialRpcComponent", cg.Component)

CONFIG_SCHEMA = (
    cv.Schema({cv.GenerateID(): cv.declare_id(SerialRpcComponent)})
    .extend(cv.COMPONENT_SCHEMA)
)

async def to_code(config):
    if request_console is not None:
        request_console(CONSOLE_RX_BUFFER_SIZE)

    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
