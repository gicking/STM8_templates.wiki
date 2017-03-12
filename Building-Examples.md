To compile and upload a STM8 program: 
  - start e.g. with a template project from folder `Projects`
  - in respective project folder:
    - set STM8 device and library options in config.h:
      - for supported devices see [stm8as.h](https://github.com/gicking/STM8_templates/blob/master/Library/Base/stm8as.h)
      - for optional features see Command Reference
    - adapt build_upload.py, e.g. upload method and PC serial port
    double-click on build_upload.py
    for cleaning up, double-click on clean.py
