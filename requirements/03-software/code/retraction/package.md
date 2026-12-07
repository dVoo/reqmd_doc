# Package: retraction

<!-- reqmd: generated -->

## retraction.c
### CODE-retraction-MARK1\_TARGET\_MPS\_X100-6df6603: MARK1\_TARGET\_MPS\_X100
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 8
x-reqmd.symbol-kind: const
trace: []
```

### CODE-retraction-MARK2\_TARGET\_MPS\_X100-8c44302: MARK2\_TARGET\_MPS\_X100
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 9
x-reqmd.symbol-kind: const
trace: []
```

### CODE-retraction-RAMP\_MS-a75da7b: RAMP\_MS
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 10
x-reqmd.symbol-kind: const
trace: []
```

### CODE-retraction-retraction\_t-4182358: retraction\_t
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 12
x-reqmd.symbol-kind: type
trace: []
```

### CODE-retraction-retraction\_step-b0e54ae: retraction\_step
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 21
x-reqmd.symbol-kind: function
trace:
  - SW-003
```

reqmd:trace SW-003
Advance the retraction profile by one control period: ramp to the model's
target speed and hold it until the line is stowed.

### CODE-retraction-retraction\_step\_mark2-9e3c50c: retraction\_step\_mark2
```yaml reqmd
status: approved
x-reqmd.imported: true
x-reqmd.source-file: firmware/retraction.c
x-reqmd.source-line: 34
x-reqmd.symbol-kind: function
trace:
  - SW-005
```

reqmd:trace SW-005
Mark II ramp: 5.5 m/s in 150 ms, then hold. Compiled in only for the Mark II
variant, but the symbol stays so its proxy page keeps the historical link.

