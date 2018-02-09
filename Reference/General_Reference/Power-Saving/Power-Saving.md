back to [Command Reference](Command-Reference)

List of commands for activating the different STM8 low-power modes. These allow battery powered operation
with minimal power consumption. 

The modes differ in possible wakeup sources, power consumption and start-up time. However,
RAM content and register settings are preserved in all modes.

Notes:
  - power consumption during **active phase** can be reduced by lowering the system clock 
    or disabling unused peripherals. Both options are not yet supported by `STM8_templates`.
  - to avoid a stuck device, remember to enable the respective wake source prior to entering
    the low-power mode 
  - for lowest power level, the MVR voltage regulator and flash are disabled in halt modes
  
  
Modes of operation:

| Mode        | Power | Vreg | Oscillators  | CPU | Peripherals | Wake Source    |
| ----------- | ----- | ---- | ------------ | --- | ----------- | -------------- |
| Active      | 0     | on   | on           | on  | on          | N/A            |
| Wait        | -     | on   | on           | off | on          | all interrupts |
| Active-Halt | --    | off  | only LSI     | off | only AWU    | AWU, ext. int. |
| Halt        | ---   | off  | off          | off | off         | ext. interrupt |


The actual current consumption depends on many details, like specific device, clock speed, supply voltage, activated peripherals etc.. Anyway, to give you an idea about the different modes, here are the typical datasheet values for a STM8S208 running from flash at 16MHz from external resonator.

| Mode        | Vdd=5V    | Vdd=3.3V  | wake time |
| ----------- | --------- | --------- | --------- |
| Active      | 9.0mA (1) | 8.4mA (1) | N/A       |
| Wait        | 2.0mA (1) | 1.6mA (1) | 0.56us    |
| Active-Halt | 11.0uA    | 9.0uA     | 50us (2)  |
| Halt        | 6.5uA     | 4.5uA     | 54us (2)  |

1) plus current for external resonator (HSE), if used 
2) plus 1ms, if HSE is used 


**Commands:**

- [lowPower_Wait()](lowPower_Wait)
- [lowPower_Halt()](lowPower_Halt)
- [lowPower_HaltAWU()](lowPower_HaltAWU)
- [AWU_resetFlag()](AWU_resetFlag)
----------
- [AWU_ISR()](AWU_ISR)

