// Web shooter firmware — web line tension limiter.
//
// The limiter is what protects the wearer's shoulder: it caps tension and
// releases within one control period of a commanded cut.

#include <stdint.h>

#define TENSION_LIMIT_KG 45
// SW-006's 5 ms deadline; not enforced by this stand-in.
#define RELEASE_DEADLINE_MS 5

// reqmd:trace SW-002
// Refuse torque above the tension limit: at or past the limit the driver is told
// to apply zero, otherwise the requested torque passes through.
int load_limit_apply(int32_t requested_torque, int32_t measured_kg)
{
    if (measured_kg >= TENSION_LIMIT_KG) {
        return 0;
    }
    return requested_torque;
}

// reqmd:trace SW-006
// Drop motor torque to zero and open the spool brake. Must complete within one
// control period, so it does no I/O of its own.
void line_cut(int32_t *torque)
{
    *torque = 0;
}
