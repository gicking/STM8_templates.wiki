Currently the STM8 Template header, libraries and examples are only compatible with STM8S (standard) and STM8A (automotive) devices. Support for the newer STM8L (low-power) line is still on the to-do list. Did I mention that volunteers are highly welcome...? 

Most of the projects have been developed for and tested with the [_STM8S Discovery Board_](http://www.st.com/en/evaluation-tools/stm8s-discovery.html) or the proprietary [_muBoard_](https://frosch.piandmore.de/en/pam9/call/public-media/event_media/160611_Vortrag_Interpreter.pdf). 

In contrast to Arduino, access to pins in _STM8\_Templates_ is **always** via physical port+pin. Therefore **no board-specific pin mapping** is used (or required), and pin assignment is only by the project files. For details see the [Command Reference](Command-Reference) or the example projects.

