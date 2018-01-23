List of commands for basic IO pin control. Due to different hardware functionalities of the STM8, the functions partly differ from [Arduino](https://www.arduino.cc/). See respective command reference for details.

All below commands are auto-loaded in Arduino-like projects, i.e. which include `main_general.h`. In other projects, include `gpio.h`. No extra `#define` is required in `config.h`, except for [configEdgeExint()](configEdgeExint) and [configEdgeTLI()](configEdgeTLI). 


## Commands
- [pinMode()](pinMode)
- [portMode()](portMode)
- [pinSet()](pinSet)
- [portSet()](portSet)
- [pinRead()](pinRead)
- [portRead()](portRead)
- [configEdgeExint()](configEdgeExint)
- [configEdgeTLI()](configEdgeTLI)

