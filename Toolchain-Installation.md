  - if required, download and install [SDCC](http://sdcc.sourceforge.net/), [Python](https://www.python.org/) and [Gnu-Make](https://www.gnu.org/software/make/) (pre-installed under Linux). Add all to $(PATH)
  - for STM8 programming via SWIM debug interface
    - Linux and MacOSX
      - download [stm8flash](https://github.com/vdudouyt/stm8flash) source code
      - install _libusb-dev_ (e.g. `sudo apt-get install libusb-1.0-0-dev`)
      - make _stm8flash_ and copy executable to `Tools`
      - grant write access to ST-Link debugger by creating a file `/etc/udev/rules.d/99-stlinkv2.rules` with content  
        `# ST-Link v1/v2`
        `SUBSYSTEM=="usb", ATTRS{idVendor}=="0483", ATTRS{idProduct}=="3744", MODE="0666"` 
        `SUBSYSTEM=="usb", ATTRS{idVendor}=="0483", ATTRS{idProduct}=="3748", MODE="0666"` 
        Note: since several versions of ST-Link exist, check the idProduct of your device via command `usb-devices`
    - Windows
      - install _stm8flash_ as above. Note however that _libusb_ support seems to be unstable
      - alternatively download [STVisualProgrammer](http://www.st.com) and adapt `build_upload.py` accordingly
  - for STM8 programming via serial bootloader (both Posix and Windows)
    - download [stm8gal](https://github.com/gicking/stm8gal) source code
    - make _stm8gal_ and copy executable to `Tools`
  - for simple Python terminal (in 'Tools')
    - install module [pySerial](http://pyserial.readthedocs.io) e.g. via `pip` command
  - if necessary, set execute permission for *.py files in project folders
  - configure your OS to launch *.py files on double-click


### Notes

  - the _STM8\_Templates_ libraries & example projects are also compatible with the [Cosmic](http://www.cosmic-software.com/) compiler and [STVisualDevelop](http://www.st.com) IDE. These are not supported by the automatic build, but allow graphical debugging which is not yet supported by SDCC 

