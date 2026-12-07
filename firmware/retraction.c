// Web shooter firmware — retraction profile controller.
//
// Two models share this file. The Mark II drivetrain allows a steeper ramp, so
// its profile is a separate symbol with its own requirement.

#include <stdint.h>

#define MARK1_TARGET_MPS_X100 450
#define MARK2_TARGET_MPS_X100 550
#define RAMP_MS 120

typedef struct {
    int32_t speed_mps_x100;
    uint16_t ramp_elapsed_ms;
    int mark2;
} retraction_t;

// reqmd:trace SW-003
// Advance the retraction profile by one control period: ramp to the model's
// target speed and hold it until the line is stowed.
void retraction_step(retraction_t *r)
{
    r->ramp_elapsed_ms += 10;
    if (r->ramp_elapsed_ms < RAMP_MS) {
        r->speed_mps_x100 = MARK1_TARGET_MPS_X100 * r->ramp_elapsed_ms / RAMP_MS;
    } else {
        r->speed_mps_x100 = MARK1_TARGET_MPS_X100;
    }
}

// reqmd:trace SW-005
// Mark II ramp: 5.5 m/s in 150 ms, then hold. Compiled in only for the Mark II
// variant, but the symbol stays so its proxy page keeps the historical link.
void retraction_step_mark2(retraction_t *r)
{
    r->ramp_elapsed_ms += 10;
    if (r->ramp_elapsed_ms < 150) {
        r->speed_mps_x100 = MARK2_TARGET_MPS_X100 * r->ramp_elapsed_ms / 150;
    } else {
        r->speed_mps_x100 = MARK2_TARGET_MPS_X100;
    }
}
