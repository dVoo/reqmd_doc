// Web shooter firmware — nozzle pressure regulator.
//
// Doc comments here carry `reqmd:trace` directives, so reqmd-code links each
// symbol to the software requirement that specifies it. The proxy pages under
// requirements/03-software/code/ are built at run time from this source
// (scripts/import-code.sh locally, the code-proxies action in CI); nothing
// generated is committed.

#include <stdint.h>

#define PRESSURE_TARGET_MBAR 40000
#define PRESSURE_LIMIT_MBAR 55000
#define SENSOR_STUCK_MS 100

typedef struct {
    int32_t pressure_mbar;
    int32_t duty;
    uint32_t last_change_ms;
    int fault_latched;
} regulator_t;

// reqmd:trace SW-001
// One 10 ms iteration of the nozzle pressure loop: read the sensor, integrate
// the error, and write the new valve duty cycle.
void regulator_tick(regulator_t *r, uint32_t now_ms)
{
    int32_t error = PRESSURE_TARGET_MBAR - r->pressure_mbar;

    (void)now_ms;
    r->duty += error / 200;
    if (r->duty < 0) {
        r->duty = 0;
    }
    if (r->duty > 1000) {
        r->duty = 1000;
    }
}

// reqmd:trace SW-004
// Close the cartridge valve and latch a fault. Called from the over-pressure
// trip; the only way out is a cartridge reinsert.
void regulator_fail_closed(regulator_t *r)
{
    r->duty = 0;
    r->fault_latched = 1;
}

// reqmd:trace SW-004
// Over-pressure trip: above the 55 bar limit, close the valve and latch the
// fault. The 100 ms stuck-sensor timeout SW-004 also requires is not
// implemented here; this body only checks pressure.
void regulator_watchdog(regulator_t *r, uint32_t now_ms)
{
    (void)now_ms;
    if (r->pressure_mbar > PRESSURE_LIMIT_MBAR) {
        regulator_fail_closed(r);
    }
}
