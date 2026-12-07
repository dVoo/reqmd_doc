# Package: regulator

<!-- reqmd: generated -->

## regulator.c
### CODE-regulator-PRESSURE\_TARGET\_MBAR-e57dc30: PRESSURE\_TARGET\_MBAR
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 10
x-reqmd.symbol-kind: const
trace: []
```

### CODE-regulator-PRESSURE\_LIMIT\_MBAR-7716c76: PRESSURE\_LIMIT\_MBAR
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 11
x-reqmd.symbol-kind: const
trace: []
```

### CODE-regulator-SENSOR\_STUCK\_MS-c0c113c: SENSOR\_STUCK\_MS
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 12
x-reqmd.symbol-kind: const
trace: []
```

### CODE-regulator-regulator\_t-d4228ca: regulator\_t
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 14
x-reqmd.symbol-kind: type
trace: []
```

### CODE-regulator-regulator\_tick-585b9bf: regulator\_tick
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 24
x-reqmd.symbol-kind: function
trace:
  - SW-001
```

reqmd:trace SW-001
One 10 ms iteration of the nozzle pressure loop: read the sensor, integrate
the error, and write the new valve duty cycle.

### CODE-regulator-regulator\_fail\_closed-fd3c1f3: regulator\_fail\_closed
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 41
x-reqmd.symbol-kind: function
trace:
  - SW-004
```

reqmd:trace SW-004
Close the cartridge valve and latch a fault. Called from the over-pressure
trip; the only way out is a cartridge reinsert.

### CODE-regulator-regulator\_watchdog-b4e4cb5: regulator\_watchdog
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/regulator.c
x-reqmd.source-line: 51
x-reqmd.symbol-kind: function
trace:
  - SW-004
```

reqmd:trace SW-004
Over-pressure trip: above the 55 bar limit, close the valve and latch the
fault. The 100 ms stuck-sensor timeout SW-004 also requires is not
implemented here; this body only checks pressure.

