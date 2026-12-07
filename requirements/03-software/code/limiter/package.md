# Package: limiter

<!-- reqmd: generated -->

## limiter.c
### CODE-limiter-TENSION\_LIMIT\_KG-b5775c4: TENSION\_LIMIT\_KG
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/limiter.c
x-reqmd.source-line: 8
x-reqmd.symbol-kind: const
trace: []
```

### CODE-limiter-RELEASE\_DEADLINE\_MS-312b008: RELEASE\_DEADLINE\_MS
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/limiter.c
x-reqmd.source-line: 9
x-reqmd.symbol-kind: const
trace: []
```

### CODE-limiter-load\_limit\_apply-5879d8e: load\_limit\_apply
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/limiter.c
x-reqmd.source-line: 14
x-reqmd.symbol-kind: function
trace:
  - SW-002
```

reqmd:trace SW-002
Refuse torque above the tension limit: at or past the limit the driver is told
to apply zero, otherwise the requested torque passes through.

### CODE-limiter-line\_cut-d4aa89c: line\_cut
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/limiter.c
x-reqmd.source-line: 25
x-reqmd.symbol-kind: function
trace:
  - SW-006
```

reqmd:trace SW-006
Drop motor torque to zero and open the spool brake. Must complete within one
control period, so it does no I/O of its own.

