#!/bin/bash
# Environment switcher for sky130-sc-lpf (portable across local installs & iic-osic-tools)
# Usage: source /path/to/sky130-sc-lpf/env_sky130.sh

_ENV_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -n "${PDK_ROOT:-}" ] && [ -d "${PDK_ROOT}/sky130A" ]; then
  export PDK_ROOT
elif [ -d "/opt/pdk/share/pdk/sky130A" ]; then
  export PDK_ROOT="/opt/pdk/share/pdk"
elif [ -d "/foss/pdks/sky130A" ]; then
  export PDK_ROOT="/foss/pdks"
elif [ -d "/usr/share/pdk/sky130A" ]; then
  export PDK_ROOT="/usr/share/pdk"
elif [ -d "/usr/local/share/pdk/sky130A" ]; then
  export PDK_ROOT="/usr/local/share/pdk"
fi

export PDK="sky130A"
export PDKPATH="${PDK_ROOT}/${PDK}"
export STD_CELL_LIBRARY="sky130_fd_sc_hd"
export SPICE_USERINIT_DIR="${_ENV_DIR}/ngspice"
export KLAYOUT_PATH="${HOME}/.klayout:${PDKPATH}/libs.tech/klayout"
export SKYWATER_MODELS="${PDKPATH}/libs.tech/combined"
export XSCHEM_USER_LIBRARY_PATH="${_ENV_DIR}/xschem"

echo "[sky130-sc-lpf] Environment switched to PDK=${PDK} (${PDKPATH})"
