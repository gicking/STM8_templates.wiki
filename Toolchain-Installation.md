  - if required, download and install [_SDCC_](http://sdcc.sourceforge.net/), Python and Gnu-Make. Add binaries to $(PATH)
  - for STM8 programming via SWIM debug interface
    - Linux and MacOSX
      - download [_stm8flash_](https://github.com/vdudouyt/stm8flash) source code
      - install libusb-dev (e.g. `sudo apt-get install libusb-1.0-0-dev`)
      - make stm8flash and copy executable to `Tools`
      - grant write access to ST-Link debugger by creating a file `/etc/udev/rules.d/99-stlinkv2.rules` with content  
        `SUBSYSTEM=="usb", ATTRS{idVendor}=="0483", ATTRS{idProduct}=="3744", MODE="0666"`  
        Note: since several versions of ST-Link exist, check the idProduct of your device via command `usb-devices`
    - Windows
      - install stm8flash as above. Note however that libusb support seems to be unstable
      - alternatively download [_STVisualProgrammer_](http://www.st.com) and adapt `build_upload.py` accordingly
  - for STM8 programming via serial bootloader (both Posix and Windows)
    - download [_stm8gal_](https://github.com/gicking/stm8gal) source code
    - make 'stm8gal' and copy executable to `Tools`
  - for Python terminal (in 'Tools')
    - install module [_pySerial_](http://pyserial.readthedocs.io) e.g. via 'pip' command
  - if necessary, set execute permission for *.py files in project folders
  - configure your OS to launch *.py files on double-click


### Notes

  - the STM8 template libraries & example projects are also compatible with [Cosmic compiler](http://www.cosmic-software.com/) and [_STVisualDevelop_](http://www.st.com) IDE. These are not supported by the automatic build, but allow graphical debugging which is not yet supported by SDCC 

