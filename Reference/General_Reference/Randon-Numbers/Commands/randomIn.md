<!--- ---------------------  --->
<!--- randomIn() description --->
<!--- ---------------------  --->

# Description

Generate a pseudo-random number within a specified range.

Notes:
  - the used **pseudo** random number generator by default starts with a fixed seed of 1. To randomize the result, call [randomSeed()](randomSeed) with a random parameter, e.g. from a floating ADC input (see example)
  

## Inclusion
<!--- declare header to include and #define required  --->

- defined in `misc.h`
- auto-loaded in `main_general.h`
- no `#define` required


## Syntax

r = randomIn(Min, Max)


## Parameters

- input: 
  - Min: lower limit of output range
  - Max: upper limit of output range

- output: 
  - none
  
  
## Returns

- pseudo-random numbers within [Min;Max]


## Example Code

The below code makes pin `PD0` (=LED on _STM8S Discovery Board_) `OUTPUT` and toggles it `HIGH` and `LOW` with random delay. 
Note that without random seed via [randomSeed()](randomSeed), the sequence is always the same.

<!--- start indent with 4 spaces for formating as code  --->

    #include "main_general.h"   // board-independent main
        
    void setup()
    {
      pinMode(PORT_D, pin0, OUTPUT);        // configure PD0 as output
    }

    void loop()
    {
      static uint8_t state=0;
      
      // toggle PD0
      pinSet(PORT_D, pin0) = state;
      state = !state;

      // wait random delay between 50..200ms
      delay(randomIn(50, 200));
    }

<!--- end indent  --->


## Relevant Tutorial

- _tbd_


## Notes and Warnings

To **avoid damage**
- for implementation details and limitations see compiler documentation for `rand()`


## See also

  - [randomSeed()](randomSeed)
  - [random()](random)
  - [map()](map)

