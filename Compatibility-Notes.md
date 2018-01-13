Currently the _STM8\_Templates_ header, libraries and examples are only compatible with STM8S (standard) and STM8A (automotive) devices. Support for the newer STM8L (low-power) line is still on the to-do list. Did I mention that volunteers are highly welcome...? 

Most of the projects have been developed for and tested with the [STM8S Discovery Board](http://www.st.com/en/evaluation-tools/stm8s-discovery.html) 
<p align="center"> 
  <img src="Images/stm8s_discovery.jpg">
</p>

and the custom [muBoard](https://frosch.piandmore.de/en/pam9/call/public-media/event_media/160611_Vortrag_Interpreter.pdf), developed at [Robert Bosch](https://www.bosch.com/) for validation of circuits and ICs.
<p align="center"> 
  <img src="Images/muBoard.jpg">
</p>

In the future I plan to also test other STM8 devices, e.g. STM8L, and different boards. However, first I want to focus on a reasonable feature set, a stable build process, and - last but not least - a useable reference. 

Note that access to pins in _STM8\_Templates_ is always via physical port+pin (unlike Arduino). Reason is that I wanted to avoid board-specific pin mapping in order to make porting to different boards more transparent. As a consequence pin assignment is done within the projects directly. For details see the [Command Reference](Command-Reference) and the provided example projects.

