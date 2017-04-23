Currently the STM8 Template header, libraries and examples are only compatible with STM8S (standard) and STM8A (automotive) devices. Support for the newer STM8L (low-power) line is still (low) on the to-do list. Did I mention that volunteers are highly welcome...? 

Most of the projects have been developed for and tested with the "STM8S Discovery Board" or the proprietary "muBoard". However, in contrast to Arduino access to pins in STM8 Templates is **always** via Port+Pin.  
Therefore **no board-specific pin mapping** is used, and pin assignment is only within your project files. For details see the [Command Reference](Command-Reference) or the example projects.

