{ pkgs }: {
  deps = [
    pkgs.libnspr
    pkgs.nss
    pkgs.dbus
    pkgs.atk
    pkgs.at-spi2-atk
    pkgs.glib
    pkgs.gbm
    pkgs.libxcb
    pkgs.xorg.libXcomposite
    pkgs.xorg.libXdamage
    pkgs.xorg.libXfixes
    pkgs.xorg.libxkbcommon
    pkgs.alsaLib
  ];
}
